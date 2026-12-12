---
name: build-eval
description: "Grades an output against pass/fail checks at a milestone and writes the result back to the project blueprint. Auto-discovers project criteria and blueprints, routes to copy, design, or code checks, and runs a bounded build-and-fix loop (code, copy, or design) with an isolated reviewer. Use when \"eval this\", \"check this against the blueprint\", \"is D2 done\", \"gate this phase\", or running an eval-driven build; not for planning a project (use build-blueprint) or editing copy directly (use copy-edit)."
---

# Build Eval

The feedback layer of a build. At each milestone it grades one output against pass/fail checks, gives a verdict with evidence, and writes the result back to the blueprint. It grades. It does not plan, and in Gate mode it does not fix.

**Not for:** planning scope or acceptance criteria (use `build-blueprint`), rewriting copy (use `copy-edit`), building a page (use `design-funnel`), closing a session or writing a build log (use your close-out routine).

## Step 1: Intake (auto-discover first)

Before asking anything, inspect the workspace root:
- Auto-load `*-blueprint.md` if one exists (ask only if multiple blueprints exist and none was named).
- Auto-load `.eval/criteria.md` if it exists. Never ask the user to repeat project rules already saved there.
- Infer Category from the output path, file type, URL, or `git diff`.

Ask only for what is still missing, in one message.

| Input | Why |
|---|---|
| Output | The file, folder, URL, diff, or pasted text to grade |
| Blueprint (auto-discovered) | `<slug>-blueprint.md` path plus a task ID (`D1`) or a phase (`Build`) |
| Category (inferred) | copy, design, code, or several |
| Project criteria (auto-discovered) | `.eval/criteria.md` or another named criteria file |
| Mode | Gate (default) or Loop (fix failing checks until they pass, within budget) |

No blueprint and no criteria: grade on Universal Floor (core + category checks) and say so in the verdict.

## Step 2: Route

Load only the rows that apply.

| Need | Load |
|---|---|
| Copy: pages, emails, posts, offers | `references/copy.md` |
| Design: pages, funnels, design systems, assets | `references/design.md` |
| Code: features, fixes, automations, deploys | `references/code.md` |
| A blueprint was given | `references/blueprint-read.md` |
| Loop mode | `references/loop.md` |

## Step 3: Build the check list

Use the 3-tier criteria stack so rules are written once at the right level. When two tiers cover the same thing, the narrower tier wins: Milestone > Project > Universal.

1. **Tier 1 — Universal Floor (always):**
   - `K1` The output delivers the real outcome for the named First user (the blueprint's `first_user`, anchored to its hypothesis and task goal, not mere activity).
   - `K2` No invented facts, stats, quotes, names, or proof.
   - `K3` Nothing extra was built. Extras go to the blueprint's Parked list.
   - **Category checks:** checks in each loaded reference. Each owned check points to the skill that owns the standard. Use that skill's Done check as written. Never copy it here.
2. **Tier 2 — Project Criteria (auto-loaded from `.eval/criteria.md`):** durable rules for this repo (brand guardrails, stack rules, and rules captured from past manual fixes). Read the criteria file's own index first if it has one, and load only the rows it names.
3. **Tier 3 — Milestone Scope (auto-loaded from `<slug>-blueprint.md`):** blueprint `Done when`, `Accept`, and `definition_of_done` lines (see `blueprint-read.md`).

Every check has an ID, one yes/no line, and the evidence that proves it (a command, a screenshot, a quoted line, or the reviewer). Never write a vague check such as "looks good".

## Step 4: Grade

The builder and the reviewer are always separate agents. The builder never grades its own work. The reviewer never edits.

1. **Builder collects raw evidence.** Follow the Evidence recipe in each loaded reference. Run commands. Take 375px and 1280px screenshots for anything with a UI. To read a live URL's text, use Firecrawl first; if it is not connected, use any web fetch tool. Screenshots need a real browser. **Evidence hygiene:** save raw logs, diffs, and screenshots only. Never write builder summaries, scores, or arguments for why a check should pass into the evidence folder.
2. **Spawn a new reviewer.** Start `agents/eval-reviewer.md` as a fresh read-only subagent for every review (read, search, and run checks only; no edits). Pass it only three things: the check list, the evidence path, and the output path. Never pass the builder's summary, reasoning, or opinion of the work. When the runtime allows choosing subagent models, prefer a different or higher-reasoning model for the reviewer to cut shared blind spots while keeping the builder model fixed across rounds. If the read-only reviewer runtime has no shell tool, the builder runs all deterministic check commands and saves stdout plus exit codes to the evidence folder, and the reviewer grades from those logs plus direct file reads. If subagents are not available, end with `STOPPED: no reviewer available`. Never grade in the builder's context.
3. **The verdict is final.** Assume FAIL until evidence proves PASS. No evidence means FAIL. The builder applies the reviewer's Fix list as written. It does not re-grade, argue, or mark a check passed. If the builder disagrees with a FAIL, put it under Needs user.

Gate mode stops here. Loop mode continues in `references/loop.md`.

## Step 5: Write back

1. **Blueprint task, on PASS:** tick the box and add the score:
   `- [x] D1 Build: Overdue check runs | Done (eval 2026-12-06, 9/9)`
2. **Blueprint task, on FAIL:** leave it open and block it:
   `- [ ] D1 Build: Overdue check runs | Blocked: eval fail A-1.1, C4`
   After either write, set front matter `status` and `updated` (rules in `references/blueprint-read.md`).
3. **Never-repeat-yourself flywheel:** when the user fixes something by hand after a verdict, draft one binary yes/no check for `.eval/criteria.md` (create it from `<skill-dir>/assets/criteria.template.md` if missing) and ask to save it. When the same rule shows up across 2 or more projects, flag it in the Promotion Queue to move up to Tier 1 (the owning skill or category reference).
4. Do not write to Notion or any tracker. Your close-out routine reads the verdict and logs it.

## Rules

1. **No evidence, no PASS.** A check passes only on something the reviewer saw.
2. **Never edit a check to make it pass.** Not in the blueprint, the criteria file, or the contract.
3. **One source per standard.** Category files point to the owning skill. Fix a standard there, not here.
4. **Gate grades only.** It never changes the output. Fixing is Loop mode or the owning skill.
5. **Ideas are not work.** Improvements no check asks for go to Parked, one line each.
6. **Private criteria stay private.** Read a private rules file by path. Never quote it into a public repo or page.
7. **Never deploy, merge, push to main, delete data, spend money, or contact anyone** unless the user approved that exact action.
8. **Builder builds, reviewer grades.** The builder never reviews its own output. The reviewer never edits it. Each review is a new subagent with no build history, so the builder's bias never reaches the grade.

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

**Done when:** every check has a PASS or FAIL with evidence, the blueprint task is ticked or blocked (when a blueprint was given), and the result block is the last thing in the reply.

## Pairs with

`build-blueprint` (acceptance criteria and checklist in) · `copy-edit` · `copy-offer` · `copy-asset` (copy standards) · `design-funnel` · `design-system` (design standards) · your close-out routine (logs the verdict)
