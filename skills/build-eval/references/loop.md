# Loop mode

Build and fix until every check passes, within a round budget. Code loops run in a git repo with scope checks. Copy and design loops send fixes to the owning skill (`copy-edit`, `copy-asset`, `copy-social`, `copy-outreach`, `design-funnel`, `design-system`) and re-grade with a fresh reviewer.

## Setup

State lives in `.eval/` at the project root. `<skill-dir>` is the installed `build-eval` folder, never the project's own `scripts/` or `assets/`.

| File | Committed | Purpose |
|---|---|---|
| `contract.md` | no | this task's contract |
| `rounds/<n>/` | no | evidence per round: check output, screenshots, verdict |
| `criteria.md` | yes | project checks, including ones added from manual fixes |
| `scores.json` | yes | ratchet log, one entry per run |

## Contract

Fill `<skill-dir>/assets/contract.template.md`. Goal, deliverable, and checks come from the blueprint task and Step 2. Ask only for what a blueprint does not hold: files in scope, approvals needed, deploy target, round budget. If approvals include deploy, deploy target cannot be `none`. For code, then run `python3 <skill-dir>/scripts/scope_check.py --init`.

## Round budget

| Type | Rounds | Reviewer |
|---|---|---|
| One-file code fix | 1 | once (diff review for B6) |
| Code feature | up to 2 | each round |
| Launch or client-facing code | 3 | each round |
| Copy or design asset | up to 2 | each round |

The contract's budget wins if lower.

## Each round

1. **Build.** Round 1 does the task. Later rounds fix only the last Fix list. Code: edit only files in scope. Copy or design: pass only the Fix list and the output to the owning skill.
2. **Scope guard (code).** `python3 <skill-dir>/scripts/scope_check.py .eval/contract.md`. Revert any out-of-scope change.
3. **Evidence.** Follow the Evidence recipe in the loaded references. Save to `.eval/rounds/<n>/`.
4. **Review.** Spawn a new reviewer with exactly: `"Grade round <n>. Contract: .eval/contract.md. Evidence: .eval/rounds/<n>/."` Add nothing about what the builder did. Never reuse a reviewer. Save the verdict to `.eval/rounds/<n>/verdict.md`.
5. **Ratchet.** A check that passed before and fails now: revert that change.
6. **Stop** when every check passes, the budget is spent, the same check fails 2 rounds in a row, or a human decision is needed (scope, money, brand, taste, trade-off).

Keep the builder model fixed across rounds so regressions stay comparable.

## Finish

1. Append the run to `.eval/scores.json` (shape: `<skill-dir>/assets/scores.example.json`), then run `python3 <skill-dir>/scripts/ratchet.py .eval/scores.json`.
2. Write back to the blueprint (SKILL.md Step 4).
3. End with the result block from SKILL.md.
