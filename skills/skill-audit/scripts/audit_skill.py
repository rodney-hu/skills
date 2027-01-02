#!/usr/bin/env python3
"""Deterministic linter for Agent Skills (SKILL.md directories).

Usage:
  python3 scripts/audit_skill.py <skill-dir> [--public] [--json]
  python3 scripts/audit_skill.py --all <skills-root> [<skills-root2> ...] [--json]
  python3 scripts/audit_skill.py --selftest            # prove every check still catches its planted defect
  python3 scripts/audit_skill.py --make-fixture <dir>  # write the planted-defect probe skill for manual evals

Public checks (H2) run when --public is passed or any ancestor folder holds a `.public-skills` marker file.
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
    r"(?:^|[\s(\[`'\"])((?:references|scripts|assets|agents|recipes|evals)/[A-Za-z0-9._/*<>-]+)"
)
MD_LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
PRIVATE_PATH_RE = re.compile(r"(/Users/[A-Za-z0-9._-]+/|/home/[A-Za-z0-9._-]+/|~/Desktop/[A-Za-z0-9._-]+)")
SECRET_RE = re.compile(r"\b(?:sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|ntn_[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,})\b")
FIRST_SECOND_PERSON_RE = re.compile(r"\b(?:I can|I will|I'm|You should|You can)\b", re.IGNORECASE)
VAGUE_DONE_RE = re.compile(
    r"\b(?:looks? (?:good|great|right|fine)|high[- ]quality|feels? right|as needed|is better)\b", re.IGNORECASE
)
KEBAB_TOKEN_RE = re.compile(r"\b([a-z0-9]+(?:-[a-z0-9]+)+)\b")
BLOCK_SCALARS = {">", "|", ">-", "|-", ">+", "|+"}
TEXT_SUFFIXES = {".md", ".py", ".sh", ".txt", ".json", ".yaml", ".yml"}
IGNORED_NAMES = {".DS_Store", "__pycache__"}
PUBLIC_MARKER = ".public-skills"
MONTH_RE = (
    r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|"
    r"Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"
)
YEAR_TOKEN_RE = re.compile(r"(?<!\d)(202[0-9])(?![\d/-])")
MONTH_BEFORE_RE = re.compile(rf"\b{MONTH_RE}\.?\s+$", re.IGNORECASE)
GUIDANCE_DATED_RE = re.compile(
    r"\b(?:202[0-9]\s+(?:algorithm|best practices|edition|guide|heuristics|limits|playbook|rules|signals|specs|standards|trends|update|weights)|"
    r"(?:algorithm|best practices|edition|guide|heuristics|limits|playbook|rules|signals|specs|standards|trends|weights)\s*(?:\(|for\s+|in\s+)?202[0-9]\b)",
    re.IGNORECASE,
)
ROUTE_STOPWORDS = {
    "when", "only", "always", "every", "your", "with", "from", "this", "that", "into",
    "short", "long", "post", "posts", "file", "files", "mode", "step", "steps", "need",
    "load", "more", "than", "they", "them", "then", "what", "just", "about", "after",
    "before", "other", "using", "used", "want", "make", "made", "does", "have", "will",
    "write", "writing", "build", "building", "check", "checks",
}
CONCRETE_LOAD_RE = re.compile(r"(?:references/|scripts/|assets/|evals/|step\s+\d|`[^`]+`|\bnone\b)", re.IGNORECASE)


def parse_frontmatter(text: str):
    """Parse YAML frontmatter (plain, quoted, and folded/literal block scalars) without dependencies."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    end_idx = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end_idx is None:
        return None, text

    fm = {}
    current_key = None
    for raw in lines[1:end_idx]:
        if not raw.strip() or raw.strip().startswith("#"):
            continue
        if ":" in raw and not raw.startswith((" ", "\t")):
            key, val = raw.split(":", 1)
            key, val = key.strip(), val.strip()
            if val in BLOCK_SCALARS:
                val = ""  # folded/literal scalar: content follows on indented lines
            elif len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
                val = val[1:-1]
            fm[key] = val.replace('\\"', '"')
            current_key = key
        elif current_key and raw.startswith((" ", "\t")):
            fm[current_key] = (fm[current_key] + " " + raw.strip()).strip()

    return fm, "\n".join(lines[end_idx + 1 :])


def is_ignored(path: Path) -> bool:
    return any(part in IGNORED_NAMES or part.endswith(".pyc") for part in path.parts)


def is_public(skill_dir: Path) -> bool:
    return any((d / PUBLIC_MARKER).is_file() for d in [skill_dir, *skill_dir.parents])


def text_files(skill_dir: Path) -> list:
    return sorted(
        p for p in skill_dir.rglob("*")
        if p.is_file() and not is_ignored(p) and p.suffix in TEXT_SUFFIXES
    )


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="replace")


def find_broken_links(skill_dir: Path, source: Path, text: str) -> list:
    """Return link targets in `text` that resolve neither from the skill root nor from the source's folder."""
    candidates = set()
    for m in REF_PATH_RE.finditer(text):
        candidates.add(m.group(1).rstrip(".,;:)'\"`"))
    for m in MD_LINK_RE.finditer(text):
        target = m.group(1).split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:", "/", "~")):
            continue
        candidates.add(target)
    broken = []
    for rel in sorted(candidates):
        if not rel or rel.endswith("/") or any(ch in rel for ch in "<>*{}$"):
            continue
        if not ((skill_dir / rel).exists() or (source.parent / rel).exists()):
            broken.append(rel)
    return broken


def is_referenced(skill_dir: Path, p: Path, corpus: dict, skill_body: str) -> bool:
    """A support file counts as referenced by exact path, bare filename (word-bounded), import, or routed folder."""
    rel = p.relative_to(skill_dir).as_posix()
    top, _, inner = rel.partition("/")
    name_re = re.compile(r"(?<![A-Za-z0-9_.-])" + re.escape(p.name) + r"(?![A-Za-z0-9_-])")
    for src, text in corpus.items():
        if src == p:
            continue
        if rel in text or (inner != p.name and inner in text) or name_re.search(text):
            return True
        if p.suffix == ".py" and re.search(rf"\b(?:import|from)\s+{re.escape(p.stem)}\b", text):
            return True
    # A grouping folder routed as a whole from SKILL.md (e.g. "references/sequences/") covers its files.
    parent_rel = p.parent.relative_to(skill_dir).as_posix()
    if parent_rel != top and re.search(re.escape(parent_rel) + r"/?(?![A-Za-z0-9_.\-/])", skill_body):
        return True
    return False


def extract_handoffs(desc: str, body: str) -> list:
    """Skill names this skill hands off to: '(use x)' in the description, backticks in Not for / Pairs with."""
    names = set()
    for m in re.finditer(r"\(use ([^)]*)\)", desc):
        names.update(KEBAB_TOKEN_RE.findall(m.group(1)))
    lines = body.splitlines()
    in_pairs = False
    for line in lines:
        if line.startswith("#"):
            in_pairs = line.lower().lstrip("#").strip().startswith("pairs with")
            continue
        if in_pairs or line.lower().startswith("**not for:**"):
            names.update(re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`", line))
    return sorted(names)


def find_route_issues(body: str) -> list:
    """Flag hollow, duplicate, or overlapping route rows pointing to different Load targets."""
    in_route = False
    tables, cur = [], []
    for line in body.splitlines():
        if re.match(r"^#{1,3}\s+", line):
            if cur:
                tables.append(cur)
                cur = []
            in_route = bool(re.search(r"\broute\b", line, re.IGNORECASE))
            continue
        if in_route:
            if line.strip().startswith("|"):
                cur.append(line.strip())
            elif cur:
                tables.append(cur)
                cur = []
    if cur:
        tables.append(cur)

    issues = []
    for tbl in tables:
        if len(tbl) < 3:
            continue
        headers = [c.strip().lower() for c in tbl[0].strip("|").split("|")]
        load_idx = next((i for i, h in enumerate(headers) if "load" in h), None)
        key_idx = next(
            (i for i, h in enumerate(headers) if any(k in h for k in ("task", "trigger", "when", "ask", "need", "asset", "mode", "situation"))),
            0,
        )
        seen_keys = []
        for row in tbl[2:]:
            cells = [c.strip() for c in row.strip("|").split("|")]
            if len(cells) <= key_idx:
                continue
            key_display = cells[key_idx]
            key_norm = re.sub(r"[`*_\"]", "", key_display).strip().lower()
            load_raw = cells[load_idx] if (load_idx is not None and load_idx < len(cells)) else ""
            if load_idx is not None and (not load_raw or not CONCRETE_LOAD_RE.search(load_raw)):
                issues.append(f"hollow route row '{key_display}' (no concrete Load target)")
            tokens = {w for w in re.findall(r"[a-z]{4,}", key_norm) if w not in ROUTE_STOPWORDS}
            for prev_key, prev_tokens, prev_load in seen_keys:
                if key_norm and key_norm == prev_key:
                    issues.append(f"duplicate route trigger '{key_display}'")
                elif tokens and prev_tokens and load_raw != prev_load:
                    jaccard = len(tokens & prev_tokens) / len(tokens | prev_tokens)
                    if jaccard >= 0.75:
                        issues.append(f"overlapping route triggers '{prev_key}' vs '{key_norm}'")
            seen_keys.append((key_norm, tokens, load_raw))
    return issues


def find_dated_guidance(skill_dir: Path, files: list, corpus: dict) -> list:
    """Flag bare hardcoded years in headings or guidance prose (excluding ISO dates, month-year citations, code fences, and copyright)."""
    refs_dir = skill_dir / "references"
    targets = [
        p for p in files
        if (p == skill_dir / "SKILL.md" or (p.suffix == ".md" and p.is_relative_to(refs_dir)))
        and p.name.upper() not in ("LICENSE", "LICENSE.MD", "NOTICE.MD")
    ]
    hits = []
    for p in targets:
        rel = p.relative_to(skill_dir).as_posix()
        in_fence = False
        for idx, line in enumerate(corpus[p].splitlines(), 1):
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence or re.search(r"\bcopyright\b", line, re.IGNORECASE):
                continue
            stripped = line.strip()
            if stripped.startswith("#"):
                for m in YEAR_TOKEN_RE.finditer(stripped):
                    if not MONTH_BEFORE_RE.search(stripped[: m.start()]):
                        hits.append(f"{rel}:{idx} ({m.group(1)} in heading)")
                        break
            elif not stripped.startswith(">"):
                m = GUIDANCE_DATED_RE.search(stripped)
                if m:
                    hits.append(f"{rel}:{idx} ({m.group(0).strip()})")
    return sorted(hits)


def audit_one_skill(skill_dir: Path, check_public: bool = False) -> dict:
    errors, warnings = [], []
    counts = {"passed": 0, "total": 0}

    def record(ok: bool, check_id: str, msg: str, severity: str = "error"):
        counts["total"] += 1
        if ok:
            counts["passed"] += 1
        else:
            (errors if severity == "error" else warnings).append({"id": check_id, "message": msg})

    def result(name=None, desc="", lines=0, handoffs=None):
        return {
            "skill": skill_dir.name, "path": str(skill_dir), "name": name, "description": desc,
            "lines": lines, "handoffs": handoffs or [], "public": check_public,
            "passed": counts["passed"], "total": counts["total"], "errors": errors, "warnings": warnings,
        }

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        record(False, "F1", f"Missing SKILL.md in {skill_dir}")
        return result()

    text = read(skill_md)
    line_count = len(text.splitlines())
    fm, body = parse_frontmatter(text)

    # F1: Frontmatter
    record(fm is not None, "F1", "SKILL.md is missing valid YAML frontmatter (--- ... ---)")
    fm = fm or {}

    # F2: Name matches folder and format
    name = fm.get("name", "").strip()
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
        desc_low = desc.lower()
        record(not FIRST_SECOND_PERSON_RE.search(desc), "F3-voice",
               "Description uses first/second person ('I can'/'You should'); prefer third person", "warning")
        record(any(k in desc_low for k in ("use when", "use for", "use whenever", "use before", "use to")),
               "F3-trigger", "Description lacks explicit trigger phrase ('Use when...' / 'Use for...')", "warning")
        record(any(k in desc_low for k in ("not for", "do not use", "skip for")),
               "F3-boundary", "Description lacks negative boundary ('not for...') to prevent false triggers", "warning")

    # P1: Line budget
    if line_count > 500:
        record(False, "P1", f"SKILL.md is {line_count} lines (hard cap 500); move detail into references/")
    elif line_count > 150:
        record(False, "P1", f"SKILL.md is {line_count} lines (target <=150); consider moving detail into references/", "warning")
    else:
        record(True, "P1", "ok")

    # P2: Shallow depth (scripts/ flat; references/ max 1 grouping subfolder)
    nested = []
    scripts_dir, refs_dir = skill_dir / "scripts", skill_dir / "references"
    if scripts_dir.is_dir():
        nested += [f"scripts/{c.name}/" for c in scripts_dir.iterdir() if c.is_dir() and not is_ignored(c)]
    if refs_dir.is_dir():
        for child in (c for c in refs_dir.iterdir() if c.is_dir() and not is_ignored(c)):
            nested += [f"references/{child.name}/{g.name}/" for g in child.iterdir() if g.is_dir() and not is_ignored(g)]
    record(not nested, "P2",
           f"Overly nested directories (keep scripts/ flat and references/ <=1 grouping subfolder): {', '.join(sorted(nested))}",
           "warning")

    files = text_files(skill_dir)
    corpus = {p: (body if p == skill_md else read(p)) for p in files}

    # L1: Links resolve, in SKILL.md and every markdown file under references/
    broken = []
    link_sources = [skill_md] + [p for p in files if p.suffix == ".md" and p.is_relative_to(refs_dir)]
    for src in link_sources:
        src_rel = src.relative_to(skill_dir).as_posix()
        broken += [f"{src_rel} -> {t}" for t in find_broken_links(skill_dir, src, corpus[src])]
    record(not broken, "L1", f"Broken links: {'; '.join(broken)}")

    # L2: Orphan files anywhere under references/ and scripts/
    orphans = [
        p.relative_to(skill_dir).as_posix()
        for folder in (refs_dir, scripts_dir) if folder.is_dir()
        for p in sorted(folder.rglob("*"))
        if p.is_file() and not is_ignored(p) and not is_referenced(skill_dir, p, corpus, body)
    ]
    record(not orphans, "L2", f"Unreferenced (orphan) files: {', '.join(orphans)}", "warning")

    # S1: Core section contract (missing sections are Blockers)
    headings = " | ".join(m.group(1).strip().lower() for m in re.finditer(r"^#{1,3}\s+(.+)$", body, re.MULTILINE))
    body_low = body.lower()
    missing = []
    if not any(k in headings for k in ("step", "route", "mode", "workflow", "process", "intake")):
        missing.append("Steps/Workflow/Modes")
    if not any(k in headings for k in ("rule", "constraint", "guardrail", "when not")):
        missing.append("Rules/Constraints")
    if not ("output" in headings or "done when" in body_low or "success criteria" in headings):
        missing.append("Output/Done-when")
    record(not missing, "S1", f"Missing core SKILL.md section(s): {', '.join(missing)}")

    # S2: Binary Done-when line (rubric C3)
    done_lines = [ln for ln in body.splitlines() if "done when" in ln.lower()]
    if not done_lines:
        record(False, "S2", "No 'Done when' line; add a binary, observable completion condition", "warning")
    else:
        # Fail only when every Done-when line is vague, so rules that quote a banned phrase ("No 'looks good'") pass.
        vague = [ln.strip() for ln in done_lines if VAGUE_DONE_RE.search(ln)]
        record(len(vague) < len(done_lines), "S2", f"Done-when line is vague (not observable): {vague[0] if vague else ''}", "warning")

    # C2-routes: Hollow, duplicate, or overlapping Route table rows (rubric C2)
    route_issues = find_route_issues(body)
    record(not route_issues, "C2-routes", f"Route table issues: {'; '.join(route_issues)}", "warning")

    # D2-dated: Hardcoded bare year labels in headings or guidance prose (rubric D2)
    dated_hits = find_dated_guidance(skill_dir, files, corpus)
    record(not dated_hits, "D2-dated", f"Hardcoded year label in guidance: {'; '.join(dated_hits)}", "warning")

    # H1: JSON and Python syntax
    syntax_errs = []
    for p in (f for f in files if f.suffix == ".json"):
        try:
            json.loads(corpus[p])
        except Exception as exc:
            syntax_errs.append(f"{p.relative_to(skill_dir)} ({exc})")
    if scripts_dir.is_dir():
        with tempfile.TemporaryDirectory() as tmpdir:
            for py_file in (f for f in files if f.suffix == ".py" and f.is_relative_to(scripts_dir)):
                try:
                    py_compile.compile(str(py_file), cfile=os.path.join(tmpdir, py_file.name + "c"), doraise=True)
                except py_compile.PyCompileError as exc:
                    syntax_errs.append(f"{py_file.relative_to(skill_dir)} ({exc.msg})")
    record(not syntax_errs, "H1", f"Syntax errors: {'; '.join(syntax_errs)}")

    # H2: Public portability (every text file in the skill, not just SKILL.md)
    if check_public:
        leaks = []
        for p in files:
            content = text if p == skill_md else corpus[p]
            rel = p.relative_to(skill_dir).as_posix()
            if PRIVATE_PATH_RE.search(content):
                leaks.append(f"{rel} (local home path)")
            if SECRET_RE.search(content):
                leaks.append(f"{rel} (secret-like token)")
        record(not leaks, "H2", f"Public portability leak: {', '.join(leaks)}")

    return result(name, desc, line_count, extract_handoffs(desc, body))


def cross_skill_checks(results: list) -> list:
    findings, seen = [], {}
    names = {r["name"] for r in results if r.get("name")}
    for r in results:
        n = r.get("name")
        if not n:
            continue
        if n in seen:
            findings.append({"id": "X1", "severity": "error", "message": f"Duplicate skill name '{n}' in {seen[n]} and {r['path']}"})
        else:
            seen[n] = r["path"]
    # X2: handoffs (rubric C4) must point at a skill in the audited set
    for r in results:
        ghosts = [h for h in r.get("handoffs", []) if h not in names]
        if ghosts:
            findings.append({"id": "X2", "severity": "warning",
                             "message": f"{r['skill']} hands off to unknown skill(s): {', '.join(ghosts)}"})
    return findings


def discover_skills(roots: list) -> list:
    dirs = []
    for root in roots:
        root_path = Path(root).resolve()
        if root_path.is_dir():
            dirs += [c for c in sorted(root_path.iterdir())
                     if c.is_dir() and not c.name.startswith(".") and (c / "SKILL.md").is_file()]
    return dirs


def print_text_report(results: list, cross_findings: list):
    total_err = sum(len(r["errors"]) for r in results) + sum(f["severity"] == "error" for f in cross_findings)
    total_warn = sum(len(r["warnings"]) for r in results) + sum(f["severity"] == "warning" for f in cross_findings)
    for r in results:
        status = "FAIL" if r["errors"] else ("WARN" if r["warnings"] else "PASS")
        print(f"[{status}] {r['skill']} ({r['lines']} lines) - {r['passed']}/{r['total']} checks")
        for e in r["errors"]:
            print(f"  ERROR [{e['id']}]: {e['message']}")
        for w in r["warnings"]:
            print(f"  WARN  [{w['id']}]: {w['message']}")
    if cross_findings:
        print("\nCross-skill findings:")
        for f in cross_findings:
            print(f"  {'ERROR' if f['severity'] == 'error' else 'WARN '} [{f['id']}]: {f['message']}")
    print(f"\nSummary: {len(results)} skill(s) audited - {total_err} error(s), {total_warn} warning(s)")


# ---------- Self-test: planted-defect fixture ----------
# Leak strings are assembled at runtime so this file never contains a real-looking path or token.
FAKE_HOME = "/Us" + "ers/bob/notes"
FAKE_TOKEN = "gh" + "p_" + "a1b2c3d4" * 3


def make_fixture(root: Path) -> Path:
    """Write probe-skill (every check has a planted defect) and clean-skill (zero findings) under root."""
    root.mkdir(parents=True, exist_ok=True)
    (root / PUBLIC_MARKER).write_text("Marks this folder as public: skill-audit runs H2 portability checks.\n")
    probe = {
        "SKILL.md": (
            "---\nname: probe-skill\ndescription: >\n  Probes things. Use when probing; not for anything else.\n---\n"
            "# Probe\n\nPlanted-defect fixture. See data.md, references/linked.md, references/group/deep.md, "
            "and [sibling](../missing-sibling/SKILL.md).\n\n## Step 1: Workflow\n\n1. Run scripts/run.py\n\n"
            "## Step 2: Route\n\n| Task | Load |\n|---|---|\n"
            "| Opening hooks | references/linked.md |\n"
            "| X opening hooks | references/group/deep.md |\n"
            "| Misc | TBD |\n\n"
            "## Rules\n\n1. None.\n\n## Output\n\n**Done when:** it looks good.\n"
        ),
        "references/linked.md": "# Algorithm Heuristics (2026)\n\nSee references/nope.md.\n",
        "references/group/deep.md": "ok\n",
        "references/group/leak.md": f"Contact {FAKE_HOME} with {FAKE_TOKEN}\n",
        "references/a.md": "x\n",
        "scripts/run.py": "print(1)\n",
        "evals/evals.json": json.dumps({"note": FAKE_HOME}) + "\n",
    }
    clean = {
        "SKILL.md": (
            "---\nname: clean-skill\ndescription: \"Cleans things. Use when cleaning; not for probing (use probe-skill).\"\n---\n"
            "# Clean\n\n## Step 1: Route\n\n| Need | Load |\n|---|---|\n"
            "| General cleaning guide | `references/guide.md` |\n"
            "| Verification script | `scripts/check.py` |\n\n"
            "## Rules\n\n1. Stay clean.\n\n## Output\n\n**Done when:** scripts/check.py exits 0.\n\n"
            "## Pairs with\n\n`probe-skill`\n"
        ),
        "references/guide.md": "Guide.\n\n## Settled decisions (2026-12-07)\n\nSource note (raw, Nov 2026).\n",
        "scripts/check.py": "print('ok')\n",
    }
    for skill, tree in (("probe-skill", probe), ("clean-skill", clean)):
        for rel, content in tree.items():
            path = root / skill / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    return root


def run_selftest() -> int:
    expected = [
        ("L1", "references/linked.md -> references/nope.md"),
        ("L1", "SKILL.md -> ../missing-sibling/SKILL.md"),
        ("L2", "references/a.md"),
        ("L2", "references/group/leak.md"),
        ("H2", "references/group/leak.md (local home path)"),
        ("H2", "references/group/leak.md (secret-like token)"),
        ("H2", "evals/evals.json (local home path)"),
        ("S2", "vague"),
        ("C2-routes", "overlapping route triggers"),
        ("C2-routes", "hollow route row"),
        ("D2-dated", "references/linked.md:1 (2026 in heading)"),
    ]
    must_not_flag = ["references/linked.md,", "references/group/deep.md", "scripts/run.py"]
    failures = []
    with tempfile.TemporaryDirectory() as tmp:
        root = make_fixture(Path(tmp))
        probe = audit_one_skill(root / "probe-skill", check_public=is_public(root / "probe-skill"))
        clean = audit_one_skill(root / "clean-skill", check_public=is_public(root / "clean-skill"))
        findings = probe["errors"] + probe["warnings"]
        for cid, needle in expected:
            if not any(f["id"] == cid and needle in f["message"] for f in findings):
                failures.append(f"missed planted defect [{cid}] {needle}")
        orphan_msgs = " ".join(f["message"] + "," for f in findings if f["id"] == "L2")
        failures += [f"false positive orphan: {n.rstrip(',')}" for n in must_not_flag if n in orphan_msgs]
        if probe["description"] != "Probes things. Use when probing; not for anything else.":
            failures.append(f"folded description parsed wrong: {probe['description']!r}")
        if clean["errors"] or clean["warnings"]:
            failures.append(f"clean-skill should pass, got: {clean['errors'] + clean['warnings']}")
        ghost = cross_skill_checks([clean, {"skill": "ghost", "name": "ghost", "path": "-", "handoffs": ["nope-skill"]}])
        if [f for f in cross_skill_checks([clean, probe]) if f["id"] == "X2"] or not any(f["id"] == "X2" for f in ghost):
            failures.append("X2 handoff check wrong")
    total = len(expected) + len(must_not_flag) + 3
    for f in failures:
        print(f"  SELFTEST FAIL: {f}")
    print(f"Selftest: {total - len(failures)}/{total} assertions passed")
    return 1 if failures else 0


def main():
    parser = argparse.ArgumentParser(description="Deterministic linter for Agent Skills.")
    parser.add_argument("targets", nargs="*", help="Skill directory, or skills root(s) when using --all")
    parser.add_argument("--all", action="store_true", help="Audit all skills under the given root directory(ies)")
    parser.add_argument("--public", action="store_true", help="Force public portability checks (H2)")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    parser.add_argument("--selftest", action="store_true", help="Run the linter against its planted-defect fixture")
    parser.add_argument("--make-fixture", metavar="DIR", help="Write probe-skill and clean-skill fixtures into DIR")
    args = parser.parse_args()

    if args.selftest:
        sys.exit(run_selftest())
    if args.make_fixture:
        print(f"Fixtures written to {make_fixture(Path(args.make_fixture).resolve())}")
        sys.exit(0)
    if not args.targets:
        parser.error("provide a skill directory, --all <root>, --selftest, or --make-fixture <dir>")

    skill_dirs = discover_skills(args.targets) if args.all else [Path(t).resolve() for t in args.targets]
    if args.all and not skill_dirs:
        print("No skills with SKILL.md found under target root(s).", file=sys.stderr)
        sys.exit(2)

    results = [audit_one_skill(sd, check_public=args.public or is_public(sd)) for sd in skill_dirs]
    cross_findings = cross_skill_checks(results) if len(results) > 1 else []

    if args.json:
        print(json.dumps({"results": results, "cross_skill": cross_findings}, indent=2))
    else:
        print_text_report(results, cross_findings)

    has_errors = any(r["errors"] for r in results) or any(f["severity"] == "error" for f in cross_findings)
    sys.exit(1 if has_errors else 0)


if __name__ == "__main__":
    main()
