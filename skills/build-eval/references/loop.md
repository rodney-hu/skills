# Loop mode (code, copy, and design)

Build and fix until every check passes, within a strict round budget. Code loops run in a git repo with scope checks. Copy and design loops route fixes to the owning skill (`copy-edit`, `copy-asset`, `design-funnel`) and re-grade with a fresh reviewer.

## Setup

All loop state lives in `.eval/` at the project root. On first run, create it and copy `<skill-dir>/assets/eval.gitignore` to `.eval/.gitignore`. Here `<skill-dir>` is the installed `build-eval` skill folder, never the project repo's own `scripts/` or `assets/`.

| File | Committed | Purpose |
|---|---|---|
| `contract.md` | no | this task's contract |
| `rounds/<n>/` | no | evidence per round: check output, screenshots, verdict |
| `criteria.md` | yes | project checks, including ones added from manual fixes |
| `scores.json` | yes | ratchet log, one entry per run |

## Contract

Fill `<skill-dir>/assets/contract.template.md`. Goal, deliverable, and checks come from the blueprint task and Step 3. Ask only for the four fields a blueprint does not hold: files in scope, approvals needed, deploy target, and round budget. If `approvals needed` includes deploy, deploy target cannot be `none`. Then run `python3 <skill-dir>/scripts/scope_check.py --init`.

## Round budget

| Size / Type | Rounds | Reviewer |
|---|---|---|
| One-file code fix | 1 | once (diff review for B6) |
| Feature (code) | up to 2 | once per round |
| Launch or client-facing (code) | 3 | every round |
| Copy or design asset | up to 2 | once per round (fixes delegated to owning skill) |

The contract's budget wins if lower.

## Each round (code)

1. **Build:** round 1 does the task. Later rounds fix only the items on the last verdict's Fix list. Edit only files in scope.
2. **Scope guard:** `python3 <skill-dir>/scripts/scope_check.py .eval/contract.md`. Revert any out-of-scope change before going on.
3. **Checks & evidence hygiene:** run every command check following the Evidence recipe in `references/code.md` (plus `design.md`/`copy.md` if applicable). Save raw outputs, diffs, and screenshots to `.eval/rounds/<n>/`. Never write builder prose, explanations, or self-scores inside `.eval/rounds/<n>/`.
4. **Review:** spawn a new reviewer subagent with exactly `"Grade round <n>. Contract: .eval/contract.md. Evidence: .eval/rounds/<n>/."` Add nothing about what the builder did or why. Never reuse a reviewer from an earlier round. Save its verdict to `.eval/rounds/<n>/verdict.md`.
5. **Ratchet:** if a check that passed before now fails, revert that change.
6. **Stop** when every check passes, the budget is spent, the same check fails 2 rounds in a row, or a human decision is needed (scope, money, brand, a trade-off).

## Copy and design loop (max 2 rounds)

Use when grading a copy or design deliverable in Loop mode so fixes stay hands-off without duplicating owning-skill standards:
1. **Round 1:** Collect raw evidence per the Evidence recipe in `references/copy.md` or `references/design.md` into `.eval/rounds/1/`. Spawn a fresh `eval-reviewer` with the check list, evidence folder, and output path.
2. **Fix via owning skill:** If FAIL, pass **only** the reviewer's Fix list and output file to the owning skill (`copy-edit`, `copy-asset`, `copy-social`, `copy-outreach`, `design-funnel`, or `design-system`). Revise only the failing checks.
3. **Round 2:** Capture fresh raw evidence into `.eval/rounds/2/` and spawn a new `eval-reviewer`.
4. **Stop** on PASS, after 2 rounds, on repeat failure of the same check, or whenever a brand/taste call belongs under Needs user.

## Model rule

Keep the **builder** model fixed across every round so regressions stay comparable. When the runtime supports picking subagent models, prefer a different or higher-reasoning model for `eval-reviewer` to reduce correlated blind spots.

## Finish

1. Append the run to `.eval/scores.json` (shape in `<skill-dir>/assets/scores.example.json`), then run `python3 <skill-dir>/scripts/ratchet.py .eval/scores.json`.
2. Write back to the blueprint (SKILL.md Step 5).
3. End with the result block from SKILL.md.
