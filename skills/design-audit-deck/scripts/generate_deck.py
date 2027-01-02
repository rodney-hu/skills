#!/usr/bin/env python3
"""Generate a self-contained offline HTML audit deck from a JSON payload (stdlib only).

Usage:
  python3 scripts/generate_deck.py <payload.json> -o <output.html> [--template <path>] [--title <override>]
"""

import argparse
import html
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from validate_payload import summarize_buckets, validate_payload  # noqa: E402

DEFAULT_TEMPLATE = SCRIPT_DIR.parent / "assets" / "deck-template.html"


def safe_json_for_script_tag(data: dict) -> str:
    """Serialize RFC 8259 JSON safely for embedding inside <script type='application/json'>."""
    raw = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return (
        raw.replace("<", "\\u003c")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


def render_deck(data: dict, template_text: str, title_override: str | None = None) -> str:
    page_title = title_override if title_override else f"{data['meta']['title']} - Audit Deck"
    rendered = template_text.replace("{{PAGE_TITLE}}", html.escape(page_title, quote=True))
    rendered = rendered.replace("{{AUDIT_PAYLOAD_JSON}}", safe_json_for_script_tag(data))
    return rendered


def main() -> int:
    parser = argparse.ArgumentParser(description="Build an offline HTML audit deck from JSON.")
    parser.add_argument("payload", help="Path to audit payload JSON file")
    parser.add_argument("-o", "--output", required=True, help="Output HTML file path")
    parser.add_argument("--template", default=str(DEFAULT_TEMPLATE), help="Optional custom HTML template path")
    parser.add_argument("--title", default=None, help="Optional HTML <title> override")
    args = parser.parse_args()

    payload_path = Path(args.payload)
    if not payload_path.is_file():
        print(f"ERROR: payload file not found: {payload_path}", file=sys.stderr)
        return 1

    template_path = Path(args.template)
    if not template_path.is_file():
        print(f"ERROR: template file not found: {template_path}", file=sys.stderr)
        return 1

    try:
        data = json.loads(payload_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid JSON in payload: {exc}", file=sys.stderr)
        return 1

    errors = validate_payload(data)
    if errors:
        print(f"ERROR: payload failed validation ({len(errors)} error(s)):", file=sys.stderr)
        for i, err in enumerate(errors, 1):
            print(f"  {i}. {err}", file=sys.stderr)
        return 1

    template_text = template_path.read_text(encoding="utf-8")
    if "{{AUDIT_PAYLOAD_JSON}}" not in template_text or "{{PAGE_TITLE}}" not in template_text:
        print("ERROR: template missing required placeholders ({{PAGE_TITLE}}, {{AUDIT_PAYLOAD_JSON}}).", file=sys.stderr)
        return 1

    output_html = render_deck(data, template_text, args.title)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(output_html, encoding="utf-8")

    counts = summarize_buckets(data)
    total = len(data["findings"])
    print(f"GENERATED: {output_path}")
    print(f"Health: {data['meta']['health_score']}/100 | Findings: {total} ({counts['ready']} ready / {counts['decision']} decision / {counts['leave']} leave)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
