# Loop mode (code)

Build and fix until every check passes. Use for code in a git repo. Copy and design fixes go back to their owning skill instead.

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

| Size | Rounds | Reviewer |
|---|---|---|
| One-file fix | 1 | once (diff review for B6) |
| Feature | up to 2 | once per round |
| Launch or client-facing | 3 | every round |

The contract's budget wins if lower.

## Each round

1. **Build:** round 1 does the task. Later rounds fix only the items on the last verdict's Fix list. Edit only files in scope.
2. **Scope guard:** `python3 <skill-dir>/scripts/scope_check.py .eval/contract.md`. Revert any out-of-scope change before going on.
3. **Checks:** run every command check. Save output and screenshots to `.eval/rounds/<n>/`.
4. **Review:** spawn a new reviewer subagent with exactly `"Grade round <n>. Contract: .eval/contract.md. Evidence: .eval/rounds/<n>/."` Add nothing about what the builder did or why. Never reuse a reviewer from an earlier round. Save its verdict to `.eval/rounds/<n>/verdict.md`.
5. **Ratchet:** if a check that passed before now fails, revert that change.
6. **Stop** when every check passes, the budget is spent, the same check fails 2 rounds in a row, or a human decision is needed (scope, money, brand, a trade-off).

Use the same model for every round. Do not switch mid-loop.

## Finish

1. Append the run to `.eval/scores.json` (shape in `<skill-dir>/assets/scores.example.json`), then run `python3 <skill-dir>/scripts/ratchet.py .eval/scores.json`.
2. Write back to the blueprint (SKILL.md Step 5).
3. End with the result block from SKILL.md.
