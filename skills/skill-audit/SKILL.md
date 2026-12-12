---
name: skill-audit
description: "Audits one skill or an entire skills library for structure, progressive disclosure, naming consistency, logic flow, and bloat, then outputs prioritized fixes or runs an improvement pass. Use when \"audit this skill\", \"audit my skills\", \"simplify this SKILL.md\", \"check skill structure\", or \"review skill architecture\"; not for grading project outputs (use build-eval) or editing copy (use copy-edit)."
---

# Skill Audit

The self-improving maintenance layer for a skills library. It checks structural health, progressive disclosure, naming consistency, logic wiring, and fluff, then returns ranked fixes or applies them and re-verifies.

**Not for:** grading project deliverables (use `build-eval`), editing prose or marketing copy (use `copy-edit`), or planning a new software project (use `build-blueprint`).

## Step 1: Intake

Inspect the target path first before asking questions. Ask only for what is missing, in one message.

| Input | Why |
|---|---|
| Target | One skill folder (e.g. `skills/copy-edit`) or `all` with a skills root directory |
| Mode | `Audit` (default, read-only report) or `Improve` (apply smallest fixes and re-audit) |
| Repo conventions | Optional. Auto-detect naming prefixes and root rules (`AGENTS.md` / `CLAUDE.md`) if present |

## Step 2: Route

Load only the files the mode needs.

| Need | Load |
|---|---|
| Every run (Audit or Improve) | `references/audit-rubric.md` |
| Improve mode, or proposing structural refactors | `references/skill-architecture.md` |

## Step 3: Audit (Deterministic First, Then Architecture)

1. **Run the deterministic linter first.** Execute `python3 scripts/audit_skill.py <target>` (or `--all <skills-root>` for a full library scan). Never manually count lines or check links when the script does it.
2. **Read the skill cleanly.** Open `SKILL.md` and only the files in `references/` or `scripts/` needed to verify logic connections and bloat.
3. **Run the architectural rubric.** Grade each check in `references/audit-rubric.md` as `PASS` or `FAIL` with specific evidence (line number, file path, or quoted phrase).
4. **Rank findings by leverage:**
   - **Blocker:** broken links, invalid frontmatter, naming mismatch, leaked private paths/secrets, contradictory logic, or missing core sections.
   - **Simplify:** bloat (`SKILL.md` >150 lines), duplicated root rules, inline schemas/examples that belong in `references/`, or manual checks that belong in `scripts/`.
   - **Polish:** tighter trigger phrasing, cleaner `Pairs with` handoffs, or missing `evals/evals.json`.

Audit mode stops here and prints the Output block.

## Step 4: Improve (Improve Mode Only)

1. **Apply the smallest edits that fix every Blocker and Simplify finding.**
   - Extract heavy tables, templates, or examples (>20 lines) into `references/<topic>.md` and link them from the Route table.
   - Cut repeated global rules; point to the root rules file instead.
   - Tighten Intake -> Route -> Steps -> Output wiring so no input or branch is orphaned.
2. **Preserve behavior.** Never drop required domain rules, safety constraints, or working scripts.
3. **Re-verify.** Run `python3 scripts/audit_skill.py <target>` again. Every Blocker must be 0 before finishing.

## Rules

1. **Script before judgment.** Always run `scripts/audit_skill.py` before grading architecture.
2. **Evidence over opinion.** Every finding cites a file, line, or command output. No vague feedback like "could be cleaner."
3. **Audit mode never edits.** Only `Improve` mode modifies skill files.
4. **One source of truth.** Never copy root rules or another skill's standard into a skill. Link or reference it.
5. **Keep public skills portable.** Flag any personal names, local home paths (`/Users/`, `~/Desktop/`), or private IDs inside public skill folders.
6. **Self-audit safe.** This skill must pass its own linter with zero errors.

## Output

End with this block:

```text
SKILL AUDIT: <PASS | NEEDS WORK | FAIL>
Target: <skill path | all (N skills)>
Mode: <Audit | Improve>
Deterministic: <passed>/<total> checks (<N> errors, <N> warnings)
Architecture: <passed>/<total> rubric checks
Findings:
- [Blocker|Simplify|Polish] <check-id> <file>: <evidence> -> <smallest fix>
Top 3 Actions:
1. <highest-leverage fix>
2. <next fix>
3. <next fix>
Verified: <command run and exit result>
```

**Done when:** `scripts/audit_skill.py` has been executed, every rubric item has a `PASS` or `FAIL` with evidence, any `Improve` edits have been re-verified by the script, and the `SKILL AUDIT` block is the last thing in the reply.

## Pairs with

`build-eval` (grades project outputs) · `copy-edit` (polishes prose) · `build-blueprint` (plans new builds)
