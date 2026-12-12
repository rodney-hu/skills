#!/usr/bin/env python3
"""Check a research-competitor JSON file against references/output-template.json.
Usage: python3 validate.py <file>.json   (exit 0 = valid, 1 = errors)"""
import json, re, sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "references" / "output-template.json"
LEVELS = ("low", "medium", "high")


def walk(tpl, val, path, errs):
    """Every template key must exist. 'a | b' strings are enums. Lists check their first template item."""
    if isinstance(tpl, dict):
        if not isinstance(val, dict):
            errs.append(f"{path} must be an object")
            return
        for k, sub in tpl.items():
            if k not in val:
                errs.append(f"missing key: {path}.{k}" if path else f"missing key: {k}")
            else:
                walk(sub, val[k], f"{path}.{k}" if path else k, errs)
    elif isinstance(tpl, list):
        if not isinstance(val, list):
            errs.append(f"{path} must be a list")
        elif tpl and isinstance(tpl[0], dict):
            for i, item in enumerate(val):
                walk(tpl[0], item, f"{path}[{i}]", errs)
    elif isinstance(tpl, str) and " | " in tpl and not isinstance(val, str):
        errs.append(f"{path} must be a string")
    elif isinstance(tpl, str) and " | " in tpl and val not in [o.strip() for o in tpl.split("|")]:
        errs.append(f"{path} must be one of: {tpl}")


def price_ok(v):
    return v == "not stated" or (isinstance(v, (int, float)) and not isinstance(v, bool) and v >= 0)


def check(d):
    errs, warns = [], []
    walk(json.load(open(TEMPLATE)), d, "", errs)
    if errs:
        return errs, warns
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", d["slug"] or ""):
        errs.append("slug must be lowercase words joined by hyphens")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d["date"] or ""):
        errs.append("date must be YYYY-MM-DD")
    for i, c in enumerate(d["competitors"]):
        if not price_ok(c["price_from"]):
            errs.append(f"competitors[{i}].price_from must be a number or 'not stated'")
    if not price_ok(d["brand"]["price_from"]):
        errs.append("brand.price_from must be a number or 'not stated'")
    q, comps = d["quality"], d["competitors"]
    if q == "INSUFFICIENT_DATA":
        if len(comps) >= 2:
            warns.append("INSUFFICIENT_DATA but 2+ rivals listed")
        return errs, warns
    if len(comps) < 2:
        errs.append("fewer than 2 rivals: quality must be INSUFFICIENT_DATA")
    if q == "PASS" and len(comps) < 3:
        errs.append("PASS needs 3+ competitors (else THIN_DATA)")
    for i, c in enumerate(comps):
        if not c["why_included"] or not c["sources"]:
            errs.append(f"competitors[{i}] needs why_included and sources")
    if not d["market"]:
        errs.append("market is empty")
    if not (d["brand"]["offer"] or d["brand"]["basis"] == "inferred"):
        errs.append("brand.offer is empty (fill it, or set brand.basis to inferred)")
    for i, w in enumerate(d["winning_campaigns"]):
        if w["evidence_strength"] not in ("strong", "medium", "weak"):
            errs.append(f"winning_campaigns[{i}].evidence_strength invalid")
    for i, b in enumerate(d["best_practices"]):
        if len(set(b["seen_in"])) < 2:
            errs.append(f"best_practices[{i}] needs 2+ rivals in seen_in")
    for i, g in enumerate(d["market_gaps"]):
        if not g["evidence"] or not g["sources"]:
            errs.append(f"market_gaps[{i}] needs evidence and sources")
        if g["basis"] in ("vendor_claim", "inferred") and g["confidence"] != "low":
            errs.append(f"market_gaps[{i}] basis {g['basis']} must have confidence low")
    for i, a in enumerate(d["differentiation_angles"]):
        if not a["gap_it_fills"] or not a["why_brand_can_win"]:
            errs.append(f"differentiation_angles[{i}] needs gap_it_fills and why_brand_can_win")
    for i, l in enumerate(d["low_hanging_fruit"]):
        if l["effort"] not in LEVELS or l["impact"] not in LEVELS:
            errs.append(f"low_hanging_fruit[{i}] needs effort and impact: low, medium, or high")
    if not d["differentiation_angles"]:
        warns.append("no differentiation_angles")
    return errs, warns


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    try:
        d = json.load(open(sys.argv[1]))
    except (OSError, json.JSONDecodeError) as e:
        print(f"FAIL: cannot read JSON: {e}")
        return 1
    errs, warns = check(d)
    for w in warns:
        print(f"warn: {w}")
    for e in errs:
        print(f"error: {e}")
    print("FAIL" if errs else "OK")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
