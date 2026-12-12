---
name: build-eval
description: "Grades an output against pass/fail checks at a milestone and writes the result back to the project blueprint. Auto-discovers project criteria and blueprints, routes to copy, design, or code checks, and can run a bounded fix loop with a fresh read-only reviewer. Use when \"eval this\", \"check this against the blueprint\", \"is D2 done\", \"gate this phase\", or running an eval-driven build; not for planning (use build-blueprint) or editing copy (use copy-edit)."
---

# Build Eval

The feedback layer of a build. At a milestone it grades one output against pass/fail checks, gives a verdict with evidence, and writes the result back to the blueprint. It grades. It does not plan. In Gate mode it does not fix.

## Step 1: Intake

Look in the workspace root before asking anything:
- Load `*-blueprint.md` if one exists. Ask only if several exist and none was named.
- Load `.eval/criteria.md` if it exists. Load only the index rows that apply.
- Infer the category (copy, design, code, or several) from the path, file type, URL, or `git diff`.

Ask once, only for what is missing: the output, the blueprint task ID (`D1`) or phase (`Build`), and the mode: **Gate** (grade once, default) or **Loop** (fix until checks pass, within budget).

Load: `references/copy.md`, `design.md`, or `code.md` for the category; `references/blueprint-read.md` when a blueprint was given; `references/loop.md` for Loop mode. If an owning skill a reference names is not installed, say so in the verdict and grade the gap checks only.

No blueprint and no criteria: grade on the Universal and category checks and say so in the verdict.

## Step 2: Build the check list

When two tiers cover the same thing, the narrower one wins: Milestone, then Project, then Universal.

1. **Universal (always):**
   - `K1` The output delivers the real outcome for the named first user. Anchor: the blueprint's `first_user` and `success_metric`, else the user's stated goal.
   - `K2` No invented facts, stats, quotes, names, or proof.
   - `K3` Nothing extra was built, and nothing from Out of scope or Parked. Extras go to Parked.
   - The checks in each loaded category reference.
2. **Project:** rules from `.eval/criteria.md`.
3. **Milestone:** the blueprint's `Done when`, `Accept`, and `definition_of_done` lines (see `blueprint-read.md`).

Every check has an ID, one yes/no line, and the evidence that proves it: a command, a screenshot, a quoted line, or the reviewer. No vague checks like "looks good".

## Step 3: Grade

1. **Collect raw evidence.** Follow the Evidence recipe in each loaded reference. Save into `.eval/rounds/<n>/` (Gate uses `.eval/rounds/gate/`). If `.eval/.gitignore` is missing, copy `<skill-dir>/assets/eval.gitignore` to it. Save raw logs, diffs, and screenshots only. Never save summaries, scores, or arguments. Read live URLs with Firecrawl first, then any web fetch tool. Screenshots need a real browser.
2. **Spawn a fresh reviewer** for every review: `agents/eval-reviewer.md`, read-only. Pass only the check list, the evidence path, and the output path. Never pass the builder's summary or reasoning. If the reviewer has no shell, the builder runs the check commands and saves stdout and exit codes as evidence. No subagents available: end with `STOPPED: no reviewer available`. Never grade in the builder's context.
3. **The verdict is final.** No evidence means FAIL. The builder applies the Fix list and never re-grades. A disagreement goes under Needs user.

Gate mode stops here. Loop mode continues in `references/loop.md`.

## Step 4: Write back

1. **Blueprint task, PASS:** `- [x] D1 Build: Overdue check runs | Done (eval 2026-12-06, 9/9)`
2. **Blueprint task, FAIL:** leave it open: `- [ ] D1 Build: Overdue check runs | Blocked: eval fail A-1.1, C4`
3. Then set front matter `status` and `updated` by the Status key in `build-blueprint/references/blueprint-template.md`. Change nothing else in the file.
4. **Manual fixes become checks.** When the user fixes something by hand after a verdict, draft one yes/no check, then ask before adding it to `.eval/criteria.md` (create it from `<skill-dir>/assets/criteria.template.md`).
5. Write nothing to Notion or any tracker. Your close-out routine reads the verdict and logs it.

## Rules

1. Never edit a check to make it pass: not in the blueprint, the criteria file, or the contract.
2. Read a private criteria file by path. Never quote it into a public repo or page.
3. Never deploy, merge, push to main, delete data, spend money, or contact anyone unless the user approved that exact action.

## Output

End with this block and nothing after it:

```
EVAL RESULT: <PASS | FAIL | STOPPED: reason>
Output: <path, URL, or commit>
Task: <blueprint task ID and title | none>
Mode: <Gate | Loop, rounds used/budget>
Score: <passed>/<total>  (last run <passed>/<total> | first run)
Checks:
- [PASS|FAIL] <id> <check>: <evidence>
Fix list: <failing ids, smallest change that would pass | none>
Written back: <blueprint line changed | criteria check added | nothing>
Parked: <none | one per line>
Needs user: <none | the decision>
```

**Done when:** every check has PASS or FAIL with evidence, the blueprint task is ticked or blocked (when a blueprint was given), and the result block is the last thing in the reply.

## Pairs with

`build-blueprint` (checks in, checklist out) · `copy-edit` · `copy-offer` · `copy-asset` · `design-funnel` · `design-system` (standards) · your close-out routine (logs the verdict)
