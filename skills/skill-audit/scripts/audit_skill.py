#!/usr/bin/env python3
"""Deterministic linter for Agent Skills (SKILL.md directories).

Usage:
  python3 scripts/audit_skill.py <skill-dir> [--public] [--json]
  python3 scripts/audit_skill.py --all <skills-root> [<skills-root2> ...] [--json]
"""

import argparse
import json
import os
import py_compile
import re
import sys
import tempfile
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9-]+$")
REF_PATH_RE = re.compile(
    r"(?:^|[\s(\[`'\"])((?:references|scripts|assets|agents|recipes)/[A-Za-z0-9._/-]+)"
)
PRIVATE_PATH_RE = re.compile(r"(/Users/[A-Za-z0-9._-]+/|/home/[A-Za-z0-9._-]+/|~/Desktop/[A-Za-z0-9._-]+)")
SECRET_RE = re.compile(r"\b(?:sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|ntn_[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,})\b")
FIRST_SECOND_PERSON_RE = re.compile(r"\b(?:I can|I will|I'm|You should|You can)\b", re.IGNORECASE)
IGNORED_NAMES = {".DS_Store", "__pycache__"}


def parse_frontmatter(text: str):
    """Parse YAML frontmatter without external dependencies."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return None, text

    fm = {}
    current_key = None
    for raw in lines[1:end_idx]:
        if not raw.strip() or raw.strip().startswith("#"):
            continue
        if ":" in raw and not raw.startswith((" ", "\t")):
            key, val = raw.split(":", 1)
            key = key.strip()
            val = val.strip()
            if len(val) >= 2 and ((val[0] == val[-1] == '"') or (val[0] == val[-1] == "'")):
                val = val[1:-1]
            val = val.replace('\\"', '"')
            fm[key] = val
            current_key = key
        elif current_key and raw.startswith((" ", "\t")):
            fm[current_key] = (fm[current_key] + " " + raw.strip()).strip()

    body = "\n".join(lines[end_idx + 1 :])
    return fm, body


def is_ignored(path: Path) -> bool:
    return any(part in IGNORED_NAMES or part.endswith(".pyc") for part in path.parts)


def audit_one_skill(skill_dir: Path, check_public: bool = False) -> dict:
    errors = []
    warnings = []
    passed = 0
    total = 0

    def record(ok: bool, check_id: str, msg: str, severity: str = "error"):
        nonlocal passed, total
        total += 1
        if ok:
            passed += 1
        elif severity == "error":
            errors.append({"id": check_id, "message": msg})
        else:
            warnings.append({"id": check_id, "message": msg})

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        record(False, "F1", f"Missing SKILL.md in {skill_dir}")
        return {
            "skill": skill_dir.name,
            "path": str(skill_dir),
            "name": None,
            "description": "",
            "lines": 0,
            "passed": passed,
            "total": total,
            "errors": errors,
            "warnings": warnings,
        }

    text = skill_md.read_text(encoding="utf-8", errors="replace")
    line_count = len(text.splitlines())
    fm, body = parse_frontmatter(text)

    # F1: Frontmatter
    record(fm is not None, "F1", "SKILL.md is missing valid YAML frontmatter (--- ... ---)")
    fm = fm or {}

    # F2: Name matches folder and format
    name = fm.get("name", "").strip()
    name_ok = bool(name) and len(name) <= 64 and bool(NAME_RE.match(name)) and name == skill_dir.name
    if not name:
        record(False, "F2", "Frontmatter missing required 'name' field")
    elif name != skill_dir.name:
        record(False, "F2", f"Frontmatter name '{name}' does not match folder '{skill_dir.name}'")
    elif not NAME_RE.match(name) or len(name) > 64:
        record(False, "F2", f"Frontmatter name '{name}' must be lowercase kebab-case (<=64 chars)")
    else:
        record(True, "F2", "ok")

    # F3: Description quality
    desc = fm.get("description", "").strip()
    if not desc:
        record(False, "F3", "Frontmatter missing required 'description' field")
    elif len(desc) > 1024:
        record(False, "F3", f"Description is {len(desc)} chars (max 1024)")
    else:
        record(True, "F3", "ok")

    if desc:
        has_voice_issue = bool(FIRST_SECOND_PERSON_RE.search(desc))
        record(
            not has_voice_issue,
            "F3-voice",
            "Description uses first/second person ('I can'/'You should'); prefer third person",
            severity="warning",
        )
        desc_low = desc.lower()
        has_trigger = any(k in desc_low for k in ("use when", "use for", "use whenever", "use before", "trigger"))
        record(
            has_trigger,
            "F3-trigger",
            "Description lacks explicit trigger phrase ('Use when...' / 'Use for...')",
            severity="warning",
        )
        has_boundary = any(k in desc_low for k in ("not for", "do not use", "skip for"))
        record(
            has_boundary,
            "F3-boundary",
            "Description lacks negative boundary ('not for...') to prevent false triggers",
            severity="warning",
        )

    # P1: Line budget
    if line_count > 500:
        record(False, "P1", f"SKILL.md is {line_count} lines (hard cap 500); move detail into references/")
    elif line_count > 150:
        record(
            False,
            "P1",
            f"SKILL.md is {line_count} lines (target <=150); consider moving detail into references/",
            severity="warning",
        )
    else:
        record(True, "P1", "ok")

    # P2: Shallow depth (scripts/ flat; references/ max 1 grouping subfolder)
    nested = []
    scripts_dir = skill_dir / "scripts"
    if scripts_dir.is_dir():
        for child in scripts_dir.iterdir():
            if not is_ignored(child) and child.is_dir():
                nested.append(f"scripts/{child.name}/")
    refs_dir = skill_dir / "references"
    if refs_dir.is_dir():
        for child in refs_dir.iterdir():
            if not is_ignored(child) and child.is_dir():
                for grandchild in child.iterdir():
                    if not is_ignored(grandchild) and grandchild.is_dir():
                        nested.append(f"references/{child.name}/{grandchild.name}/")
    record(
        not nested,
        "P2",
        f"Overly nested directories (keep scripts/ flat and references/ <=1 grouping subfolder): {', '.join(sorted(nested))}",
        severity="warning",
    )

    # L1: Linked files exist
    raw_links = set()
    for match in REF_PATH_RE.finditer(body):
        rel = match.group(1).rstrip(".,;:)'\"`")
        if any(ch in rel for ch in ("<", ">", "*", "{", "}")):
            continue
        if rel.endswith("/"):
            continue
        raw_links.add(rel)

    missing_links = [rel for rel in sorted(raw_links) if not (skill_dir / rel).exists()]
    record(
        not missing_links,
        "L1",
        f"Broken relative links in SKILL.md: {', '.join(missing_links)}",
    )

    # L2: Orphan files in references/ and scripts/
    corpus_parts = [body]
    for folder in ("references", "scripts", "recipes", "agents"):
        d = skill_dir / folder
        if d.is_dir():
            for p in d.rglob("*"):
                if p.is_file() and not is_ignored(p) and p.suffix in (".md", ".py", ".sh", ".txt"):
                    corpus_parts.append(p.read_text(encoding="utf-8", errors="replace"))

    orphans = []
    for folder in ("references", "scripts"):
        d = skill_dir / folder
        if not d.is_dir():
            continue
        for p in sorted(d.iterdir()):
            if not p.is_file() or is_ignored(p):
                continue
            fname = p.name
            stem = p.stem
            rel = f"{folder}/{fname}"
            mentioned_in_skill = (rel in body) or (fname in body)
            if mentioned_in_skill:
                continue
            # Allow Python helper modules imported by sibling scripts
            if folder == "scripts" and p.suffix == ".py":
                imported = any(
                    (f"import {stem}" in c or f"from {stem}" in c)
                    for c in corpus_parts[1:]
                )
                if imported:
                    continue
            # Allow references referenced from another reference
            mentioned_elsewhere = any(fname in c for c in corpus_parts[1:])
            if not mentioned_elsewhere:
                orphans.append(rel)

    record(
        not orphans,
        "L2",
        f"Unreferenced (orphan) files: {', '.join(orphans)}",
        severity="warning",
    )

    # S1: Core section contract
    headings = [m.group(1).strip().lower() for m in re.finditer(r"^#{1,3}\s+(.+)$", body, re.MULTILINE)]
    heading_blob = " | ".join(headings)
    body_low = body.lower()
    has_workflow = any(k in heading_blob for k in ("step", "route", "mode", "workflow", "process", "intake"))
    has_rules = any(k in heading_blob for k in ("rule", "constraint", "guardrail", "when not"))
    has_output = ("output" in heading_blob) or ("done when" in body_low) or ("success criteria" in heading_blob)
    missing_sections = []
    if not has_workflow:
        missing_sections.append("Steps/Workflow/Modes")
    if not has_rules:
        missing_sections.append("Rules/Constraints")
    if not has_output:
        missing_sections.append("Output/Done-when")
    record(
        not missing_sections,
        "S1",
        f"Missing core SKILL.md section(s): {', '.join(missing_sections)}",
        severity="warning",
    )

    # H1: JSON and Python syntax checks
    syntax_errs = []
    for json_file in skill_dir.rglob("*.json"):
        if is_ignored(json_file):
            continue
        try:
            json.loads(json_file.read_text(encoding="utf-8"))
        except Exception as exc:
            syntax_errs.append(f"{json_file.relative_to(skill_dir)} ({exc})")

    scripts_dir = skill_dir / "scripts"
    if scripts_dir.is_dir():
        with tempfile.TemporaryDirectory() as tmpdir:
            for py_file in scripts_dir.rglob("*.py"):
                if is_ignored(py_file):
                    continue
                try:
                    cfile = os.path.join(tmpdir, py_file.name + "c")
                    py_compile.compile(str(py_file), cfile=cfile, doraise=True)
                except py_compile.PyCompileError as exc:
                    syntax_errs.append(f"{py_file.relative_to(skill_dir)} ({exc.msg})")

    record(not syntax_errs, "H1", f"Syntax errors: {'; '.join(syntax_errs)}")

    # H2: Public portability check (private paths / secrets)
    if check_public:
        leaks = []
        for p in [skill_md] + list((skill_dir / "references").glob("*.md") if (skill_dir / "references").is_dir() else []):
            content = p.read_text(encoding="utf-8", errors="replace")
            if PRIVATE_PATH_RE.search(content):
                leaks.append(f"{p.relative_to(skill_dir)} (local home path)")
            if SECRET_RE.search(content):
                leaks.append(f"{p.relative_to(skill_dir)} (secret-like token)")
        record(not leaks, "H2", f"Public portability leak: {', '.join(leaks)}")

    return {
        "skill": skill_dir.name,
        "path": str(skill_dir),
        "name": name,
        "description": desc,
        "lines": line_count,
        "passed": passed,
        "total": total,
        "errors": errors,
        "warnings": warnings,
    }


def cross_skill_checks(results: list) -> list:
    findings = []
    seen = {}
    for r in results:
        n = r.get("name")
        if not n:
            continue
        if n in seen:
            findings.append(f"Duplicate skill name '{n}' in {seen[n]} and {r['path']}")
        else:
            seen[n] = r["path"]
    return findings


def discover_skills(roots: list) -> list:
    dirs = []
    for root in roots:
        root_path = Path(root).resolve()
        if not root_path.is_dir():
            continue
        for child in sorted(root_path.iterdir()):
            if child.is_dir() and not child.name.startswith(".") and (child / "SKILL.md").is_file():
                dirs.append(child)
    return dirs


def print_text_report(results: list, cross_findings: list):
    total_err = sum(len(r["errors"]) for r in results)
    total_warn = sum(len(r["warnings"]) for r in results)
    for r in results:
        status = "FAIL" if r["errors"] else ("WARN" if r["warnings"] else "PASS")
        print(f"[{status}] {r['skill']} ({r['lines']} lines) — {r['passed']}/{r['total']} checks")
        for e in r["errors"]:
            print(f"  ERROR [{e['id']}]: {e['message']}")
        for w in r["warnings"]:
            print(f"  WARN  [{w['id']}]: {w['message']}")
    if cross_findings:
        print("\nCross-skill findings:")
        for f in cross_findings:
            print(f"  ERROR [X1]: {f}")
    print(f"\nSummary: {len(results)} skill(s) audited — {total_err} error(s), {total_warn} warning(s)")


def main():
    parser = argparse.ArgumentParser(description="Deterministic linter for Agent Skills.")
    parser.add_argument("targets", nargs="+", help="Skill directory, or skills root(s) when using --all")
    parser.add_argument("--all", action="store_true", help="Audit all skills under the given root directory(ies)")
    parser.add_argument("--public", action="store_true", help="Force public portability checks")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    if args.all:
        skill_dirs = discover_skills(args.targets)
        if not skill_dirs:
            print("No skills with SKILL.md found under target root(s).", file=sys.stderr)
            sys.exit(2)
    else:
        skill_dirs = [Path(t).resolve() for t in args.targets]

    results = []
    for sd in skill_dirs:
        auto_public = args.public or ("skills/skills" in str(sd).replace("\\", "/"))
        results.append(audit_one_skill(sd, check_public=auto_public))

    cross_findings = cross_skill_checks(results) if len(results) > 1 else []

    if args.json:
        print(json.dumps({"results": results, "cross_skill": cross_findings}, indent=2))
    else:
        print_text_report(results, cross_findings)

    has_errors = any(r["errors"] for r in results) or bool(cross_findings)
    sys.exit(1 if has_errors else 0)


if __name__ == "__main__":
    main()
