#!/usr/bin/env python3
"""Check a research-brand JSON file against references/output-template.json.
Usage: python3 validate.py <file>.json [template.json]"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_TEMPLATE = os.path.join(HERE, "..", "references", "output-template.json")


def enum_of(v):
    """A template string like 'a | b | c' is an enum. Return its options, else None."""
    if isinstance(v, str) and " | " in v:
        return [o.strip() for o in v.split("|")]
    return None


def walk(t, d, path, errs):
    if isinstance(t, dict):
        if not isinstance(d, dict):
            errs.append(f"{path or 'root'} must be an object")
            return
        for k, tv in t.items():
            if k not in d:
                errs.append(f"missing key: {path + k}")
            else:
                walk(tv, d[k], f"{path}{k}.", errs)
    elif isinstance(t, list):
        if not isinstance(d, list):
            errs.append(f"{path.rstrip('.')} must be a list")
        elif t and isinstance(t[0], dict):
            for i, item in enumerate(d):
                walk(t[0], item, f"{path.rstrip('.')}[{i}].", errs)
    else:
        opts = enum_of(t)
        key = path.rstrip(".")
        if opts and d not in opts:
            errs.append(f"{key} must be one of: {', '.join(opts)}")


def filled(items, field):
    return [x for x in items if isinstance(x, dict) and x.get(field)]


def check(d, t):
    errs, warns = [], []
    walk(t, d, "", errs)
    if errs:
        return errs, warns
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", d["slug"]):
        errs.append("slug must be lowercase kebab-case, e.g. acme-co")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d["date"]):
        errs.append("date must be YYYY-MM-DD")
    q = d["quality"]
    if q == "PASS":
        if len(filled(d["voice_samples"], "text")) < 3:
            errs.append("PASS needs 3+ voice_samples with text (else THIN_DATA)")
        if len(filled(d["proof_signals"], "source")) < 2:
            errs.append("PASS needs 2+ proof_signals with a source (else THIN_DATA)")
        if len(filled(d["observations"], "source")) < 3:
            errs.append("PASS needs 3+ observations with a source (else THIN_DATA)")
        if not d["core_offer"] or not d["niche"]:
            errs.append("PASS needs core_offer and niche")
    if q in ("THIN_DATA", "INSUFFICIENT_DATA") and not d["quality_notes"]:
        errs.append(f"{q} needs quality_notes")
    for i, s in enumerate(d["voice_samples"]):
        if s.get("text") and not s.get("source"):
            errs.append(f"voice_samples[{i}] has no source")
    if d["url"] and not str(d["url"]).startswith(("http://", "https://")):
        warns.append("url should start with http:// or https://")
    return errs, warns


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    tpath = sys.argv[2] if len(sys.argv) == 3 else DEFAULT_TEMPLATE
    with open(tpath, encoding="utf-8") as f:
        t = json.load(f)
    with open(sys.argv[1], encoding="utf-8") as f:
        try:
            d = json.load(f)
        except json.JSONDecodeError as e:
            sys.exit(f"FAIL: not valid JSON: {e}")
    errs, warns = check(d, t)
    for w in warns:
        print(f"WARN: {w}")
    for e in errs:
        print(f"FAIL: {e}")
    if errs:
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
