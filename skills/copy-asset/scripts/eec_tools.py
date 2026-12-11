#!/usr/bin/env python3
"""Helpers for 5-day email courses (EECs). No dependencies.

Commands:
  offer     Build an offer name + subtitle from parts.
  validate  Check an offer JSON and lesson emails against the checklist rules.
  package   Turn approved emails into Markdown, CSV, and JSON files.

Offer JSON shape:
  {"name": "...", "subtitle": "...", "audience": "...",
   "mistakes": [{"mistake": "...", "cost": "..."}, ... x5]}
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

ANCHORS = ["Playbook", "Blueprint", "Roadmap", "Field Guide", "Toolkit",
           "Checklist", "Starter Kit", "System", "Map", "Crash Course"]
SOFT_WORDS = ["struggle", "difficult", "frustrat", "hard time", "challenging"]
HYPE_WORDS = ["leverage", "synergy", "game-changer", "game changer", "utilize",
              "unlock", "unleash", "optimize", "elevate", "empower", "seamless",
              "robust", "supercharge", "delve", "journey", "in today's world"]
RUNUPS = ["here is the cost of waiting", "here's the cost of waiting",
          "here's something i learned", "here is something i learned",
          "here's the thing", "here is the thing", "here's what i want you to know",
          "here is what i want you to know", "the real hesitation is",
          "picture the scene", "start, and the next step gets clear",
          "no perfect time", "no perfect week", "no perfect moment",
          "let's dive in", "the truth is",
          "you already have what you need", "i hope this helps", "i hope the course helped"]
DASHES = ["\u2014", "\u2013"]  # em dash, en dash
LINK_RE = re.compile(r"\[[A-Z][A-Z \-]*LINK\]|https?://\S+")
HEDGE_WORDS = ["maybe", "might", "probably", "sort of", "kind of", "kinda", "perhaps"]
SECTION_MARKERS = ["mistake", "why", "fix"]  # headers expected in lessons


# ---------- offer ----------
def build_offer(audience, topic, costs, anchor, objection=None, count=5, alias=None):
    if len(costs) != 3:
        sys.exit("Give exactly 3 costs.")
    if anchor not in ANCHORS:
        print(f"note: '{anchor}' is not a standard anchor noun ({', '.join(ANCHORS)})",
              file=sys.stderr)
    name = f"The {audience} {anchor}"
    subtitle = (f"{count} Mistakes {alias or audience} Make With {topic} That Cause "
                f"{costs[0]}, {costs[1]}, And {costs[2]} (And How To Fix Them)")
    if objection:
        subtitle = subtitle[:-1] + f" Even If {objection})"
    repeats = shared_words(name, subtitle)
    return {"name": name, "subtitle": subtitle, "repeated_words": repeats}


def shared_words(a, b):
    skip = {"the", "and", "to", "with", "of", "a", "make", "how", "them", "fix", "that"}
    wa = {w.lower() for w in re.findall(r"[A-Za-z']+", a)} - skip
    wb = {w.lower() for w in re.findall(r"[A-Za-z']+", b)} - skip
    return sorted(wa & wb)


# ---------- validate ----------
def validate_offer(offer):
    issues = []
    if "people" in offer.get("audience", "").lower():
        issues.append("Audience is generic ('people'). Name the group.")
    mistakes = offer.get("mistakes", [])
    if len(mistakes) != 5:
        issues.append(f"Expected 5 mistakes, found {len(mistakes)}.")
    for i, m in enumerate(mistakes, 1):
        if not m.get("cost"):
            issues.append(f"Mistake {i} has no cost.")
    sub = offer.get("subtitle", "")
    if "fix them" not in sub.lower():
        issues.append("Subtitle should end with the fix promise.")
    if not any(a.lower() in offer.get("name", "").lower() for a in ANCHORS):
        issues.append("Name has no anchor noun.")
    numbers = len(re.findall(r"\d", sub)) + 2 * sub.count("[NEED")  # a NEED slot stands in for a user figure
    if numbers < 2:
        issues.append("Subtitle costs need more numbers (aim for 2 of 3 with a number).")
    for w in SOFT_WORDS:
        if w in sub.lower():
            issues.append(f"Soft word '{w}' in subtitle. Say what actually happens.")
    rep = shared_words(offer.get("name", ""), sub)
    if rep:
        issues.append(f"Words repeated between name and subtitle: {', '.join(rep)}")
    return issues


def validate_copy(text):
    """Slop checks that apply to any email or page (no EEC structure)."""
    skip = ("words (limit", "PS blocks")  # a sequence file holds several emails
    return [i for i in validate_email(text, -1) if not any(k in i for k in skip)]


def validate_email(text, day):
    issues = []
    low = text.lower()
    words = len(re.findall(r"\S+", text))
    if words > 1000:
        issues.append(f"{words} words (limit ~1,000).")
    for r in RUNUPS:
        if r in low.replace("\u2019", "'"):
            issues.append(f"Run-up or empty saying: '{r}'. State the point.")
    for d in DASHES:
        if d in text:
            issues.append(f"{text.count(d)} em/en dash(es). Use a period, comma, colon, or parentheses.")
    if day == 0:
        bullets = len(re.findall(r"^\s*(?:[-*]|\d+[.)])\s+", text, re.M))
        if bullets < 5:
            issues.append(f"Day 0 lists {bullets} items (needs all 5 lesson topics).")
        if "reply" not in low:
            issues.append("Day 0 has no reply ask.")
    if 1 <= day <= 4 and "tomorrow" not in low:
        issues.append("No tease for tomorrow's lesson.")
    if day >= 1:
        headers = [h.lower() for h in re.findall(r"^#{2,4}\s*(.+)$", text, re.M)]
        for marker in SECTION_MARKERS:
            if not any(marker in h for h in headers):
                issues.append(f"No section header containing '{marker}'.")
        bullets = len(re.findall(r"^\s*[-*]\s+", text, re.M))
        if bullets < 9:
            issues.append(f"Only {bullets} bullets (need 3 to 5 in each of 3 sections).")
    for w in HYPE_WORDS:
        if w in low:
            issues.append(f"Hype word: '{w}'.")
    for w in HEDGE_WORDS:
        if re.search(rf"\b{re.escape(w)}\b", low):
            issues.append(f"Hedge word: '{w}'.")
    ps_count = len(re.findall(r"^\s*P\.?\s?S\.?", text, re.M | re.I))
    if ps_count > 1:
        issues.append(f"{ps_count} PS blocks (max 1).")
    return issues


# ---------- package ----------
def split_email(text):
    subject = ""
    m = re.search(r"^Subject:\s*(.+)$", text, re.M)
    if m:
        subject = m.group(1).strip()
        text = text[:m.start()] + text[m.end():]
    return subject, text.strip()


def package(emails, offer, out):
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for i, path in enumerate(emails):
        subject, body = split_email(path.read_text())
        rows.append({"day": i, "delay_days": i, "subject": subject or f"Day {i}", "body": body})
    with open(out / "sequence.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["day", "delay_days", "subject", "body"])
        w.writeheader()
        w.writerows(rows)
    md = [f"# {offer.get('name', 'Email course')}", "", offer.get("subtitle", ""), ""]
    for r in rows:
        md += [f"## Day {r['day']}: {r['subject']}", "", r["body"], "", "---", ""]
    (out / "sequence.md").write_text("\n".join(md))
    (out / "sequence.json").write_text(json.dumps({"offer": offer, "emails": rows}, indent=2))
    return [out / "sequence.csv", out / "sequence.md", out / "sequence.json"]


def main():
    p = argparse.ArgumentParser(description="EEC helper tools")
    sub = p.add_subparsers(dest="cmd", required=True)

    o = sub.add_parser("offer", help="build offer name and subtitle")
    o.add_argument("--audience", required=True)
    o.add_argument("--topic", required=True)
    o.add_argument("--cost", action="append", required=True, help="repeat 3 times")
    o.add_argument("--anchor", default="Playbook")
    o.add_argument("--objection")
    o.add_argument("--alias", help="other words for the audience in the subtitle, to avoid repeats")

    v = sub.add_parser("validate", help="check offer and lesson emails")
    v.add_argument("--offer", type=Path)
    v.add_argument("--email", type=Path, action="append", default=[],
                   help="lesson files in order, Day 0 first")
    v.add_argument("--copy", type=Path, action="append", default=[],
                   help="any email or page file: slop checks only (dashes, hype, hedges, run-ups)")

    k = sub.add_parser("package", help="export emails")
    k.add_argument("--offer", type=Path, required=True)
    k.add_argument("--email", type=Path, action="append", required=True)
    k.add_argument("--out", type=Path, default=Path("eec-package"))

    a = p.parse_args()
    if a.cmd == "offer":
        print(json.dumps(build_offer(a.audience, a.topic, a.cost, a.anchor, a.objection, alias=a.alias), indent=2))
    elif a.cmd == "validate":
        report, failed = {}, False
        if a.offer:
            report["offer"] = validate_offer(json.loads(a.offer.read_text()))
        targets = set()
        for day, path in enumerate(a.email):
            text = path.read_text()
            report[f"day_{day} ({path.name})"] = validate_email(text, day)
            targets |= set(LINK_RE.findall(text))
        for path in a.copy:
            report[f"copy ({path.name})"] = validate_copy(path.read_text())
        if len(targets) > 1:
            report["course"] = [f"{len(targets)} link targets ({', '.join(sorted(targets))}). Use one."]
        for key, issues in report.items():
            print(f"{key}: {'PASS' if not issues else 'FIX'}")
            for i in issues:
                print(f"  - {i}")
            failed = failed or bool(issues)
        sys.exit(1 if failed else 0)
    else:
        for f in package(a.email, json.loads(a.offer.read_text()), a.out):
            print(f)


if __name__ == "__main__":
    main()
