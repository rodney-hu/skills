# Canonical Skill Architecture

Reference blueprint for creating or refactoring skills under the Agent Skills (`SKILL.md`) standard.

## 1. Directory Layout (3-Tier Progressive Disclosure)

```text
<domain>-<action>/
├── SKILL.md              # Tier 1 (YAML frontmatter) + Tier 2 (core workflow, target <=150 lines, hard cap 500)
├── references/           # Tier 3 (Read on demand): schemas, rubrics, examples; flat or max 1 grouping subfolder
│   └── <topic>.md
├── scripts/              # Tier 3 (Run without reading): deterministic validators, linters, parsers
│   └── <check>.py
├── assets/               # Optional static templates copied into user projects
└── evals/                # Optional regression prompts and binary assertions (point prompts at real or generated fixtures)
    └── evals.json
```

## 2. Naming Conventions

- **Skill folder & `name`:** lowercase kebab-case (`^[a-z0-9-]+$`, max 64 chars). Folder name must match `name` in YAML frontmatter.
- **Category prefix:** Group related skills by domain prefix (e.g., `build-*`, `copy-*`, `design-*`, `gtm-*`, `research-*`, `skill-*`, or `my-*` for private personal workflows).
- **Supporting files:** kebab-case for markdown/JSON (`audit-rubric.md`), snake_case for Python scripts (`audit_skill.py`). Keep `scripts/` flat and `references/` flat (or at most 1 grouping subfolder, linked directly from `SKILL.md`).
- **Cross-skill files:** name the other skill and the file (`copy-asset`'s `eec_tools.py`), never a relative path into its folder. Paths like `scripts/<check>.py` always resolve inside the current skill.
- **Public library marker:** a `.public-skills` file in the public skills root turns on portability checks (`H2`) for every skill beneath it.

## 3. Frontmatter Contract (Tier 1)

```yaml
---
name: domain-action
description: "One-sentence third-person summary of what it does. Use when <concrete trigger phrases or file types>; not for <adjacent out-of-scope tasks> (use <sibling-skill>)."
---
```

- Max 1,024 characters.
- Third-person voice ("Audits...", "Grades...", "Writes..."), never "I can help you...".
- Include explicit trigger keywords and negative boundaries so the agent picks the right skill among dozens.

## 4. `SKILL.md` Section Contract (Tier 2)

Target **60 to 150 lines**. Keep this skeleton:

1. **Title + 1–2 line summary + `**Not for:**`**
2. **`## Step 1: Intake`**: Compact table of required/optional inputs; auto-discover before asking.
3. **`## Step 2: Route`**: Table mapping mode or condition -> `references/*.md` to load.
4. **`## Step 3: Steps`**: Numbered, imperative workflow. Call `scripts/*` for deterministic checks.
5. **`## Rules`**: 4 to 8 crisp, non-negotiable constraints. Never repeat global root rules.
6. **`## Output`**: Exact output shape + binary `**Done when:**` line.
7. **`## Pairs with`**: One-line list of upstream/downstream sibling skills.
