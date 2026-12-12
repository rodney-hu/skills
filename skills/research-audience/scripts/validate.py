#!/usr/bin/env python3
"""Check a research-audience JSON file. Usage: python3 validate.py <file>.json"""
import json
import os
import sys

TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "output-template.json")
# Old files used "brand" and had no slug or date. They pass with a warning.
LEGACY_OK = {"brand_name": "brand"}
SOFT = ("slug", "date", "brand_input")

TOP = ["skill", "url", "buyer_type", "quality", "quality_notes", "sources", "icp",
       "target_archetype", "audience_problem", "pains", "audience_desires", "audience_fears",
       "voice_of_customer", "activation_language", "activation_moments", "old_way_new_way",
       "transformation_statement", "audience_identity_trigger", "core_insight", "messaging"]
MSG = ["positioning", "core_promise", "cost_of_inaction", "angles", "hooks", "objections",
       "proof_points", "cta_options", "words_use", "words_avoid"]
B2B = ["company_type", "size_and_stage", "job_titles", "economic_buyer", "buying_triggers", "where_they_look"]
B2C = ["who_they_are", "where_they_are_stuck", "archetype", "where_they_look"]


def check(d):
    errs, warns = [], []
    d = dict(d)
    if "brand_name" not in d and "brand" in d:
        d["brand_name"] = d["brand"]
        warns.append("old key 'brand': rename to 'brand_name'")
    tpl = json.load(open(TEMPLATE, encoding="utf-8"))
    for k, v in tpl.items():
        if k in d:
            if isinstance(v, str) and " | " in v and d[k] not in v.split(" | ") and k not in ("date",):
                errs.append(f"{k} must be one of: {v}")
        elif k in SOFT:
            warns.append(f"missing key: {k}")
        else:
            errs.append(f"missing key: {k}")
    errs += [f"missing key: {k}" for k in TOP if k not in d and f"missing key: {k}" not in errs]
    if errs:
        return errs, warns
    if not d["brand_name"]:
        errs.append("brand_name is empty")
    if d.get("date") and not (len(d["date"]) == 10 and d["date"][4] == "-"):
        errs.append("date must be YYYY-MM-DD")
    bt = d["buyer_type"]
    if bt not in ("b2b", "b2c"):
        errs.append("buyer_type must be 'b2b' or 'b2c'")
    q = d["quality"]
    if q not in ("PASS", "THIN_DATA", "INSUFFICIENT_DATA"):
        errs.append("quality must be PASS, THIN_DATA, or INSUFFICIENT_DATA")
    icp = d["icp"]
    for k in ("in_their_words", "who_to_skip"):
        if not icp.get(k):
            errs.append(f"icp.{k} is empty")
    if bt in ("b2b", "b2c"):
        need = B2B if bt == "b2b" else B2C
        block = icp.get(bt) or {}
        errs += [f"icp.{bt}.{k} is empty" for k in need if not block.get(k)]
    if not d["pains"]:
        errs.append("pains is empty")
    for i, p in enumerate(d["pains"]):
        coi = p.get("cost_of_inaction") or {}
        if not coi.get("what_they_lose"):
            errs.append(f"pains[{i}] has no cost_of_inaction")
        if coi.get("basis") not in ("source", "estimate"):
            errs.append(f"pains[{i}].cost_of_inaction.basis must be 'source' or 'estimate'")
    for i, v in enumerate(d["voice_of_customer"]):
        if v.get("tag") not in ("verbatim", "synthesized"):
            errs.append(f"voice_of_customer[{i}].tag must be verbatim or synthesized")
        if v.get("tag") == "verbatim" and not v.get("source"):
            errs.append(f"voice_of_customer[{i}] is verbatim but has no source")
    al = [a for a in d["activation_language"] if a.get("quote") and a.get("source")]
    if len(al) < 3 and q == "PASS":
        errs.append("PASS needs 3+ activation_language quotes with sources (else THIN_DATA)")
    if not 3 <= len(d["activation_moments"]) <= 5:
        warns.append("activation_moments should have 3 to 5 items")
    if len(d["old_way_new_way"]) < 2:
        warns.append("old_way_new_way should have 2+ rows")
    ts = d["transformation_statement"].strip().lower()
    if not ts.startswith("from ") or " to " not in ts or "..." in ts:
        errs.append("transformation_statement must read 'From X to Y'")
    m = d["messaging"]
    errs += [f"messaging.{k} is empty" for k in MSG if not m.get(k)]
    for k in ("pain", "desire", "identity"):
        if not (m.get("angles") or {}).get(k):
            errs.append(f"messaging.angles.{k} is empty")
    if q == "THIN_DATA" and not d["quality_notes"]:
        errs.append("THIN_DATA needs quality_notes")
    return errs, warns


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        try:
            d = json.load(f)
        except json.JSONDecodeError as e:
            sys.exit(f"FAIL: not valid JSON: {e}")
    errs, warns = check(d)
    for w in warns:
        print(f"WARN: {w}")
    for e in errs:
        print(f"FAIL: {e}")
    if errs:
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
