---
name: build-eval-loop
description: "Turns a rough ask into a goal contract (Spec Mode) and iterates builds against pass/fail checks with a read-only reviewer and score ratchet until done. Use for specs, contracts, or eval-driven builds."
---

# Build Eval Loop

Two modes in one contract-driven system: **Phase 0 (Spec Mode)** turns a rough ask into a contract; **Phases 1–7 (Eval Loop)** build to that contract, grade each round via a read-only reviewer, fix only failing checks, and enforce a score ratchet.

All loop state lives in `.eval/` at the project root:

| File | Committed | Purpose |
|---|---|---|
| `contract.md` | no | this task's contract |
| `rounds/<n>/` | no | evidence per round: check output, screenshots, verdict |
| `handoff.md` | no | 5-line handoff for the next session |
| `checklist.md` | yes | standing project checks added from manual fixes |
| `scores.json` | yes | ratchet log, one entry per version |
| `golden.md` | yes | best example per artifact type |
| `parked.md` | yes | ideas raised during builds, never built without approval |

On first run, create `.eval/` and copy `${CLAUDE_SKILL_DIR}/assets/eval.gitignore` to `.eval/.gitignore`.

---

## 0. Spec Mode (When Given a Rough Ask Without a Contract)

Use when the user asks to write a spec, brief a builder agent, or turn a rough ask into a contract. Fill `${CLAUDE_SKILL_DIR}/assets/build-spec.template.md` (see `${CLAUDE_SKILL_DIR}/references/spec-examples.md` for shape):
- **Context / Inputs:** repo, existing files, constraints.
- **Goal & Deliverable:** one-line outcome + named artifact/path/URL.
- **Plan:** concise numbered steps naming the files.
- **Checks:** pass/fail items with explicit evidence (command, screenshot, or reviewer); pick menus from `${CLAUDE_SKILL_DIR}/references/checklists.md` plus task-specific `G1`, `G2` checks. Never write vague checks ("looks good", "is clean").
- **Files in scope & Out of scope:** exact globs so `scope_check.py` can guard boundaries.
- **Approvals needed, Deploy target, Tier & Round budget:** exact actions requiring user approval (`push`, `deploy`, `merge`, `delete`, `spend`, `contact`, or `none`).

Stop and return the spec for confirmation if the user only asked for a spec, or proceed directly to Phase 1 if executing the loop.

---

## 1. Load the Contract

Input is `$ARGUMENTS`: a path to a contract, or a goal and plan inline (write inline contracts to `.eval/contract.md` using `${CLAUDE_SKILL_DIR}/assets/contract.template.md`).

A valid contract must have: goal, deliverable, checks (pass/fail + evidence), files in scope, out of scope, approvals needed, deploy target, tier, and round budget. If `approvals needed` includes `deploy`, `deploy target` cannot be `none`. If a field is missing or vague, stop and return the gap — do not guess.

Then:
- Append applicable standing checks from `.eval/checklist.md`.
- Run `python3 ${CLAUDE_SKILL_DIR}/scripts/scope_check.py --init`.
- Read the latest entry in `.eval/scores.json` (passed checks form the ratchet floor).
- Check `.eval/golden.md` if an entry exists for this artifact type.

---

## 2. Tier & Models

| Tier | Use for | Checks | Reviewer | Rounds |
|---|---|---|---|---|
| Light | copy tweak, one-file fix | automated only | none | 1 |
| Standard | feature, page | automated + reviewer | `eval-reviewer`, 1 pass/round | up to 2 |
| Full | client-facing, launch | full menus + ratchet + golden | `eval-reviewer` every round | 3 |

Contract's round budget wins if lower; never exceed the tier cap.
- **Builder:** session model (e.g. Sonnet). Do not upgrade mid-loop; if the same check fails twice, stop.
- **Reviewer:** `eval-reviewer` (pinned to Opus, read-only). Research/lookups: `haiku` subagent.

---

## 3. Round Loop

For round `n = 1` to budget:
1. **Build:** Round 1 implements the plan; later rounds fix only failing checks. Edit only files in scope.
2. **Scope guard:** Run `python3 ${CLAUDE_SKILL_DIR}/scripts/scope_check.py .eval/contract.md`. Revert any out-of-scope change (`git checkout -- <file>` or remove new out-of-scope file) before continuing.
3. **Automated checks:** Run every command check, save output to `.eval/rounds/<n>/`, and capture 375px + 1280px screenshots for UI checks.
4. **Review** (Standard, Full): Run `eval-reviewer` in the **foreground** (`"Grade round <n>. Contract: .eval/contract.md. Evidence: .eval/rounds/<n>/."`) and save its verdict to `.eval/rounds/<n>/verdict.md`. If `eval-reviewer` is unavailable, spawn a read-only Opus subagent (`Read, Grep, Glob, Bash`) using `${CLAUDE_SKILL_DIR}/agents/eval-reviewer.md`. Its verdict is final — never overrule or alter evidence.
5. **Ratchet:** Revert immediately if any previously passing check regresses.
6. **Stop** when: every check passes, budget is spent, the same check fails in 2 consecutive rounds, or a human decision is required (scope, money, brand, unsettled trade-off).

**Ideas are not work:** Log out-of-scope improvements to `.eval/parked.md` with date; never build them in this loop.

---

## 4. Record & Finish

1. Append round results to `.eval/scores.json` (format in `${CLAUDE_SKILL_DIR}/assets/scores.example.json`) and run `python3 ${CLAUDE_SKILL_DIR}/scripts/ratchet.py .eval/scores.json`.
2. Update `.eval/golden.md` on a passing Full-tier run that matches or beats the golden bar.
3. **Manual fixes become checks:** When the user fixes something by hand or supplies a follow-up fix contract, add a pass/fail check to `.eval/checklist.md`.
4. **Context hygiene:** Run `/compact` when heavy (keeping goal, deliverable, check pass/fail IDs, decisions, touched files, round #) and re-read `.eval/contract.md` before editing.
5. Write 5-line `.eval/handoff.md` (goal, passed/total, what changed, what's open, next step) and run your project close-out routine if tracked.
6. End with this block and nothing after it:

```
EVAL RESULT: <PASS | STOPPED: reason>
Goal: <one line>
Tier: <tier>  Rounds: <used>/<budget>  Models: builder <model>, reviewer opus
Score: <passed>/<total>  (last version <passed>/<total>, delta <+/-n>)
Checks:
- [PASS|FAIL] <id> <check> — <evidence path or command result>
Regressions: <none | ids, reverted>
Parked ideas: <none | one per line>
Needs user: <none | the decision>
Artifact: <the deliverable: path, URL, or commit>
```

## Rules
- Never deploy, merge, push to main, delete data, spend money, or contact anyone unless explicitly listed under Approvals needed AND explicitly approved by the user.
- Never edit the contract to make a check pass; never mark PASS without pointed evidence.
