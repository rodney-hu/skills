#!/usr/bin/env python3
"""Validate a design-audit-deck JSON payload (stdlib only).

Usage:
  python3 scripts/validate_payload.py <payload.json> [--json]
"""

import argparse
import json
import re
import sys
from pathlib import Path

AUDIT_TYPES = {"notion", "folders", "skills", "code", "cro", "ui", "general"}
METRIC_STATUSES = {"green", "yellow", "red", "info"}
NODE_HEALTHS = {"green", "yellow", "red"}
THEME_MODES = {"dark", "light"}
THEME_ELEMENTS = {"fire", "water", "earth", "air", "aether"}
BUCKETS = {"ready", "decision", "leave"}
IMPACTS = {"high", "medium", "low"}
DECISIONS = {"approve", "skip", "pending"}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def _is_non_empty_str(val) -> bool:
    return isinstance(val, str) and len(val.strip()) > 0


def _is_scalar_or_none(val) -> bool:
    return val is None or isinstance(val, (str, int, float, bool))


def validate_payload(data) -> list[str]:
    """Return a list of validation error strings (empty list means valid)."""
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["Root payload must be a JSON object."]

    # meta
    meta = data.get("meta")
    if not isinstance(meta, dict):
        errors.append("Missing or invalid 'meta' object.")
    else:
        for req in ("title", "audited_target"):
            if not _is_non_empty_str(meta.get(req)):
                errors.append(f"meta.{req} must be a non-empty string.")
        if meta.get("audit_type") not in AUDIT_TYPES:
            errors.append(f"meta.audit_type must be one of {sorted(AUDIT_TYPES)}.")
        gen_at = meta.get("generated_at")
        if not isinstance(gen_at, str) or not DATE_RE.match(gen_at):
            errors.append("meta.generated_at must be an ISO date string (YYYY-MM-DD).")
        score = meta.get("health_score")
        if isinstance(score, bool) or not isinstance(score, int) or not (0 <= score <= 100):
            errors.append("meta.health_score must be an integer between 0 and 100.")
        metrics = meta.get("metrics")
        if not isinstance(metrics, list) or not (1 <= len(metrics) <= 5):
            errors.append("meta.metrics must be an array with 1 to 5 items.")
        else:
            for idx, m in enumerate(metrics):
                if not isinstance(m, dict):
                    errors.append(f"meta.metrics[{idx}] must be an object.")
                    continue
                if not _is_non_empty_str(m.get("label")):
                    errors.append(f"meta.metrics[{idx}].label must be a non-empty string.")
                val = m.get("value")
                if not isinstance(val, (str, int, float)) or isinstance(val, bool) or (isinstance(val, str) and not val.strip()):
                    errors.append(f"meta.metrics[{idx}].value must be a non-empty string or number.")
                if m.get("status") not in METRIC_STATUSES:
                    errors.append(f"meta.metrics[{idx}].status must be one of {sorted(METRIC_STATUSES)}.")
        bullets = meta.get("summary_bullets")
        if not isinstance(bullets, list) or not (1 <= len(bullets) <= 5):
            errors.append("meta.summary_bullets must be an array with 1 to 5 non-empty strings.")
        else:
            for idx, b in enumerate(bullets):
                if not _is_non_empty_str(b):
                    errors.append(f"meta.summary_bullets[{idx}] must be a non-empty string.")

    # theme (optional)
    theme = data.get("theme")
    if theme is not None:
        if not isinstance(theme, dict):
            errors.append("theme must be an object when provided.")
        else:
            if "mode" in theme and theme["mode"] not in THEME_MODES:
                errors.append(f"theme.mode must be one of {sorted(THEME_MODES)}.")
            if "element" in theme and theme["element"] not in THEME_ELEMENTS:
                errors.append(f"theme.element must be one of {sorted(THEME_ELEMENTS)}.")

    # flow_map (optional)
    node_ids: set[str] = set()
    flow_map = data.get("flow_map")
    if flow_map is not None:
        if not isinstance(flow_map, dict):
            errors.append("flow_map must be an object when provided.")
        else:
            if not _is_non_empty_str(flow_map.get("title")):
                errors.append("flow_map.title must be a non-empty string.")
            nodes = flow_map.get("nodes")
            if not isinstance(nodes, list) or not (1 <= len(nodes) <= 9):
                errors.append("flow_map.nodes must be an array with 1 to 9 items.")
            else:
                for idx, n in enumerate(nodes):
                    if not isinstance(n, dict):
                        errors.append(f"flow_map.nodes[{idx}] must be an object.")
                        continue
                    nid = n.get("id")
                    if not _is_non_empty_str(nid):
                        errors.append(f"flow_map.nodes[{idx}].id must be a non-empty string.")
                    elif nid in node_ids:
                        errors.append(f"Duplicate flow_map node id '{nid}'.")
                    else:
                        node_ids.add(nid)
                    if not _is_non_empty_str(n.get("label")):
                        errors.append(f"flow_map.nodes[{idx}].label must be a non-empty string.")
                    if n.get("health") not in NODE_HEALTHS:
                        errors.append(f"flow_map.nodes[{idx}].health must be one of {sorted(NODE_HEALTHS)}.")
                    for opt in ("subtitle", "metric"):
                        if opt in n and n[opt] is not None and not isinstance(n[opt], str):
                            errors.append(f"flow_map.nodes[{idx}].{opt} must be a string or null.")
            edges = flow_map.get("edges")
            if not isinstance(edges, list) or len(edges) > 16:
                errors.append("flow_map.edges must be an array with 0 to 16 items.")
            else:
                for idx, e in enumerate(edges):
                    if not isinstance(e, dict):
                        errors.append(f"flow_map.edges[{idx}] must be an object.")
                        continue
                    src = e.get("from")
                    dst = e.get("to")
                    if src not in node_ids:
                        errors.append(f"flow_map.edges[{idx}].from '{src}' does not match any node id.")
                    if dst not in node_ids:
                        errors.append(f"flow_map.edges[{idx}].to '{dst}' does not match any node id.")
                    if e.get("health") not in NODE_HEALTHS:
                        errors.append(f"flow_map.edges[{idx}].health must be one of {sorted(NODE_HEALTHS)}.")
                    if "label" in e and e["label"] is not None and not isinstance(e["label"], str):
                        errors.append(f"flow_map.edges[{idx}].label must be a string or null.")

    # findings
    findings = data.get("findings")
    if not isinstance(findings, list) or not (1 <= len(findings) <= 200):
        errors.append("findings must be an array with 1 to 200 items.")
    else:
        seen_ids: set[str] = set()
        for idx, f in enumerate(findings):
            prefix = f"findings[{idx}]"
            if not isinstance(f, dict):
                errors.append(f"{prefix} must be an object.")
                continue
            fid = f.get("id")
            if not _is_non_empty_str(fid):
                errors.append(f"{prefix}.id must be a non-empty string.")
            elif fid in seen_ids:
                errors.append(f"Duplicate finding id '{fid}'.")
            else:
                seen_ids.add(fid)
            if f.get("bucket") not in BUCKETS:
                errors.append(f"{prefix}.bucket must be one of {sorted(BUCKETS)}.")
            if not _is_non_empty_str(f.get("root_cause")):
                errors.append(f"{prefix}.root_cause must be a non-empty string.")
            if f.get("impact") not in IMPACTS:
                errors.append(f"{prefix}.impact must be one of {sorted(IMPACTS)}.")
            if not _is_non_empty_str(f.get("title")):
                errors.append(f"{prefix}.title must be a non-empty string.")
            if not _is_non_empty_str(f.get("plain_summary")):
                errors.append(f"{prefix}.plain_summary must be a non-empty string.")
            if f.get("default_decision") not in DECISIONS:
                errors.append(f"{prefix}.default_decision must be one of {sorted(DECISIONS)}.")

            nid = f.get("node_id")
            if nid is not None and nid != "":
                if not isinstance(nid, str):
                    errors.append(f"{prefix}.node_id must be a string or null.")
                elif flow_map is None:
                    errors.append(f"{prefix}.node_id '{nid}' set, but flow_map is absent.")
                elif nid not in node_ids:
                    errors.append(f"{prefix}.node_id '{nid}' does not match any flow_map node id.")

            diff = f.get("diff")
            if diff is not None:
                if not isinstance(diff, dict):
                    errors.append(f"{prefix}.diff must be an object or null.")
                else:
                    for req in ("target", "field"):
                        if not _is_non_empty_str(diff.get(req)):
                            errors.append(f"{prefix}.diff.{req} must be a non-empty string.")
                    for key in ("current", "proposed"):
                        if key not in diff:
                            errors.append(f"{prefix}.diff.{key} key is required (use '' or null for intentional blanks).")
                        elif not _is_scalar_or_none(diff.get(key)):
                            errors.append(f"{prefix}.diff.{key} must be a string, number, boolean, or null.")

            tech = f.get("technical_detail")
            if not isinstance(tech, dict):
                errors.append(f"{prefix}.technical_detail must be an object.")
            else:
                for req in ("location", "evidence", "proposed_action"):
                    if not _is_non_empty_str(tech.get(req)):
                        errors.append(f"{prefix}.technical_detail.{req} must be a non-empty string.")

    return errors


def summarize_buckets(data: dict) -> dict[str, int]:
    counts = {"ready": 0, "decision": 0, "leave": 0}
    for f in data.get("findings", []):
        b = f.get("bucket")
        if b in counts:
            counts[b] += 1
    return counts


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a design-audit-deck JSON payload.")
    parser.add_argument("payload", help="Path to payload JSON file")
    parser.add_argument("--json", action="store_true", help="Output result as JSON")
    args = parser.parse_args()

    payload_path = Path(args.payload)
    if not payload_path.is_file():
        msg = f"File not found: {payload_path}"
        if args.json:
            print(json.dumps({"valid": False, "errors": [msg]}))
        else:
            print(f"INVALID: {msg}", file=sys.stderr)
        return 1

    try:
        data = json.loads(payload_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        msg = f"JSON parse error: {exc}"
        if args.json:
            print(json.dumps({"valid": False, "errors": [msg]}))
        else:
            print(f"INVALID: {msg}", file=sys.stderr)
        return 1

    errors = validate_payload(data)
    if errors:
        if args.json:
            print(json.dumps({"valid": False, "errors": errors}, indent=2))
        else:
            print(f"INVALID: {len(errors)} error(s) found:", file=sys.stderr)
            for i, err in enumerate(errors, 1):
                print(f"  {i}. {err}", file=sys.stderr)
        return 1

    counts = summarize_buckets(data)
    total = len(data["findings"])
    if args.json:
        print(json.dumps({"valid": True, "total": total, "buckets": counts}))
    else:
        print(f"VALID: {total} findings ({counts['ready']} ready / {counts['decision']} decision / {counts['leave']} leave)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
