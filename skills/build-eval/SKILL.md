---
name: build-eval
description: "Grades an output against pass/fail checks at a milestone and writes the result back to the project blueprint. Routes to copy, design, or code checks, adds blueprint acceptance criteria and optional project criteria, and can run a build-and-fix loop for code. Use when \"eval this\", \"check this against the blueprint\", \"is D2 done\", \"gate this phase\", or running an eval-driven build; not for planning a project (use build-blueprint) or editing copy (use copy-edit)."
---

# Build Eval

The feedback layer of a build. At each milestone it grades one output against pass/fail checks, gives a verdict with evidence, and writes the result back to the blueprint. It grades. It does not plan, and in Gate mode it does not fix.

**Not for:** planning scope or acceptance criteria (use `build-blueprint`), rewriting copy (use `copy-edit`), building a page (use `design-funnel`), closing a session or writing a build log (use your close-out routine).

## Step 1: Intake (one message)

Ask only for what is missing.

| Input | Why |
|---|---|
| Output | The file, folder, URL, diff, or pasted text to grade |
| Blueprint (optional) | `<slug>-blueprint.md` path plus a task ID (`D1`) or a phase (`Build`) |
| Category | copy, design, code, or several. Infer it from the output when obvious |
| Project criteria (optional) | A criteria file to add, such as `.eval/criteria.md` or a team rules index |
| Mode | Gate (default) or Loop (build and fix code until checks pass) |

No blueprint and no criteria: grade on core + category checks and say so in the verdict.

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

Three layers. When two layers cover the same thing, the narrower one wins: project over category over core.

1. **Core (always):**
   - `K1` The output does the one job in the goal or task.
   - `K2` No invented facts, stats, quotes, names, or proof.
   - `K3` Nothing extra was built. Extras go to the blueprint's Parked list.
2. **Category:** the checks in each loaded reference. Each one points to the skill that owns the standard. Use that skill's Done check as written. Never copy it here.
3. **Project (optional):** blueprint lines (see `blueprint-read.md`), then each rule in the criteria file. Read the criteria file's own index first if it has one, and load only the rows it names.

Every check has an ID, one yes/no line, and the evidence that proves it (a command, a screenshot, a quoted line, or the reviewer). Never write a vague check such as "looks good".

## Step 4: Grade

The builder and the reviewer are always separate agents. The builder never grades its own work. The reviewer never edits.

1. **Builder collects evidence.** Run commands. Take 375px and 1280px screenshots for anything with a UI. To read a live URL's text, use Firecrawl first; if it is not connected, use any web fetch tool. Screenshots need a real browser. Save raw evidence only. Do not score it, and do not write why it should pass.
2. **Spawn a new reviewer.** Start `agents/eval-reviewer.md` as a fresh read-only subagent for every review (read, search, and run checks only; no edits). Pass it only three things: the check list, the evidence path, and the output path. Never pass the builder's summary, reasoning, or opinion of the work. If the read-only reviewer runtime has no shell tool, the builder runs all deterministic check commands and saves stdout plus exit codes to the evidence folder, and the reviewer grades from those logs plus direct file reads. If subagents are not available, end with `STOPPED: no reviewer available`. Never grade in the builder's context.
3. **The verdict is final.** No evidence means FAIL. The builder applies the reviewer's Fix list as written. It does not re-grade, argue, or mark a check passed. If the builder disagrees with a FAIL, put it under Needs user.

Gate mode stops here. Loop mode continues in `references/loop.md`.

## Step 5: Write back

1. **Blueprint task, on PASS:** tick the box and add the score:
   `- [x] D1 Build: Overdue check runs | Done (eval 2026-12-06, 9/9)`
2. **Blueprint task, on FAIL:** leave it open and block it:
   `- [ ] D1 Build: Overdue check runs | Blocked: eval fail A-1.1, C4`
3. **Manual fixes become checks:** when the user fixes something by hand after a verdict, add a yes/no check for it to the project criteria file (create `.eval/criteria.md` if none was given). Ask first.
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
