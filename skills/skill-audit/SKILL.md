---
name: skill-audit
description: "Audits one skill or an entire skills library for structure, progressive disclosure, naming consistency, logic flow, and bloat, then outputs prioritized fixes or runs an improvement pass. Use when \"audit this skill\", \"audit my skills\", \"simplify this SKILL.md\", \"check skill structure\", or \"review skill architecture\"; not for grading project outputs (use build-eval) or editing copy (use copy-edit)."
---

# Skill Audit

Maintenance layer for a skills library. It checks structure, progressive disclosure, naming, logic wiring, and fluff, then returns ranked fixes or applies them and re-verifies. Every finding the linter missed becomes a new linter check (Step 5), so each Improve run makes the next audit stricter.

**Not for:** grading project deliverables (use `build-eval`), editing prose or marketing copy (use `copy-edit`), or planning a new software project (use `build-blueprint`).

## Step 1: Intake

Inspect the target path first before asking questions. Ask only for what is missing, in one message.

| Input | Why |
|---|---|
| Target | One skill folder (e.g. `skills/copy-edit`) or `all` with a skills root directory |
| Mode | `Audit` (default, read-only report) or `Improve` (apply smallest fixes, promote checks, re-audit) |
| Repo conventions | Optional. Root rules file (`AGENTS.md` / `CLAUDE.md`) and naming prefixes; auto-detect, used in Step 3 |

Script paths below are relative to this skill's folder. Prefix them with the skill's location when running from elsewhere.

## Step 2: Route

Load only the files the mode needs.

| Need | Load |
|---|---|
| Every run (Audit or Improve) | `references/audit-rubric.md` |
| Improve mode, or proposing structural refactors | `references/skill-architecture.md` |
| Step 5 Promote, or any edit to the linter | `scripts/audit_skill.py` (fixture and selftest sections) |

## Step 3: Audit (Deterministic First, Then Architecture)

1. **Run the deterministic linter first.** Execute `python3 scripts/audit_skill.py <target>` (or `--all <skills-root>` for a library). Never count lines or check links by hand when the script does it. If the script changed since its last commit, run `python3 scripts/audit_skill.py --selftest` first and stop on any failure.
2. **Load repo conventions.** Read the root rules file and list the naming prefixes in use. Use them for rubric `D1` (duplicated rules) and naming consistency.
3. **Read the skill cleanly.** Open `SKILL.md` and only the files in `references/` or `scripts/` needed to verify logic connections and bloat.
4. **Run the architectural rubric.** Grade each check in `references/audit-rubric.md` as `PASS` or `FAIL` with specific evidence (line number, file path, or quoted phrase).
5. **Rank findings by leverage:**
   - **Blocker:** every script `ERROR`, plus rubric fails for contradictory logic, unwired inputs or modes (`C1`, `C2`), or a capability the skill claims but never performs.
   - **Simplify:** script `WARN` for `P1`, `P2`, `L2`; duplicated root rules; inline schemas or examples that belong in `references/`; manual checks that belong in `scripts/`.
   - **Polish:** script `WARN` for `F3-*`, `S2`, `X2`; tighter trigger phrasing; cleaner `Pairs with` handoffs; missing `evals/evals.json`.
   - **Promote:** a defect the rubric caught that a regex, path, or count could have caught. Feeds Step 5.

Audit mode stops here and prints the Output block. When an audit surfaces multiple changes for human approval, hand the findings to `design-audit-deck` to generate an interactive HTML review deck.

## Step 4: Improve (Improve Mode Only)

1. **Apply the smallest edits that fix every Blocker and Simplify finding.**
   - Extract heavy tables, templates, or examples (>20 lines) into `references/<topic>.md` and link them from the Route table.
   - Cut repeated global rules; point to the root rules file instead.
   - Tighten Intake -> Route -> Steps -> Output wiring so no input or branch is orphaned.
2. **Preserve behavior.** Never drop required domain rules, safety constraints, or working scripts.
3. **Re-verify both layers.** Run `python3 scripts/audit_skill.py <target>` again and re-grade every rubric item that failed. Blockers must be 0 before finishing.

## Step 5: Promote (Improve Mode Only)

Turn each Promote finding into a permanent check:

1. Add the check to `audit_one_skill` (or `cross_skill_checks` for library-wide rules) in `scripts/audit_skill.py`.
2. Plant the matching defect in `make_fixture` and add its expected ID and message to `run_selftest`.
3. When a script finding is wrong (false positive), calibrate the check and add a must-not-flag case instead.
4. Run `python3 scripts/audit_skill.py --selftest`, then the linter across the full library, and fix or report any new hits.

## Rules

1. **Script before judgment.** Always run `scripts/audit_skill.py` before grading architecture.
2. **Evidence over opinion.** Every finding cites a file, line, or command output. No vague feedback like "could be cleaner."
3. **Audit mode never edits.** Only `Improve` mode modifies skill files or the linter.
4. **One source of truth.** Never copy root rules or another skill's standard into a skill. Reference another skill's files by skill name and filename, never by a relative path into its folder.
5. **Keep public skills portable.** Flag any personal names, local home paths (`/Users/`, `~/Desktop/`), or private IDs inside public skill folders. The linter catches paths and tokens; personal names are a judgment check. A `.public-skills` marker file in a parent folder turns on the `H2` check.
6. **Self-audit safe.** This skill must pass its own linter and `--selftest` with zero errors.

## Output

Status: `FAIL` if any Blocker remains, `NEEDS WORK` if any Simplify or Promote finding remains, otherwise `PASS`.

End with this block:

```text
SKILL AUDIT: <PASS | NEEDS WORK | FAIL>
Target: <skill path | all (N skills)>
Mode: <Audit | Improve>
Deterministic: <passed>/<total> checks (<N> errors, <N> warnings)
Architecture: <passed>/<total> rubric checks
Findings:
- [Blocker|Simplify|Polish|Promote] <check-id> <file>: <evidence> -> <smallest fix>
Promoted: <new check IDs added to the linter | none>
Top 3 Actions:
1. <highest-leverage fix>
2. <next fix>
3. <next fix>
Verified: <commands run and exit results>
```

**Done when:** `scripts/audit_skill.py` has been executed, every rubric item has a `PASS` or `FAIL` with evidence, any `Improve` edits have been re-verified by the script and re-graded against the rubric, `--selftest` exits 0 if the linter changed, and the `SKILL AUDIT` block is the last thing in the reply.

## Pairs with

`design-audit-deck` (interactive HTML approval deck for multi-change audits) · `build-eval` (grades project outputs) · `copy-edit` (polishes prose) · `build-blueprint` (plans new builds)
