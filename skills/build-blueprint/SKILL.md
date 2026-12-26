---
name: build-blueprint
description: "Turns a raw idea into one project file, <slug>-blueprint.md: tracker keys, MVP brief, phase-tagged checklist with Done-when lines, decisions, research. Use when \"I have an idea\", \"blueprint this\", \"flesh this out\", or starting a build project; not for grading (use build-eval) or campaign plans (use gtm-campaign-brief)."
---

# Build Blueprint

Turns a raw idea into one file that every agent and tracker reads. It plans the project. It does not build it.

**Not for:** grading or eval loops (`build-eval`), campaign plans (`gtm-campaign-brief`), session close-out (your close-out routine), design tokens (`design-system`), deep research (`research-competitor`, `research-audience`).

## Step 1: Intake (one message)

First, play the idea back in 3 lines: what it is, who it is for, what it produces. Then ask only for what is missing. Never invent facts.

| Input | Why |
|---|---|
| The idea | Raw notes are fine |
| First user | One named person or group, never "everyone" |
| The one outcome | What has to happen to prove the idea was right |
| Constraints | Time, budget, solo or team, tools that must or cannot be used |
| Deliverable | The artifact that will exist when done, and where it lives (URL, repo, folder) |
| Owner and repo | Who is accountable; repo link or `none` (optional). Tags: propose 2 to 3, the user confirms |
| Existing inputs | Notes, research files, design system (optional) |
| Market check | Yes or no (default: no for internal tools, yes for anything sold) |

Ask at most 2 rounds of questions. Anything still unknown goes in the file as `Unknown: needs <what>`.

## Step 2: Route

| Situation | Do |
|---|---|
| Idea is clear | Step 3 |
| Fuzzy idea, or more than 3 features | Push back first: "Which one, if it worked, would make the others irrelevant?" Then Step 3 |
| Market check = yes | 3 to 5 searches (Firecrawl first, else web search): who solves this today, what users complain about. One verdict line in Research. Deeper: `research-competitor` |
| Blueprint already exists | Update it in place (Update mode below) |

## Step 3: Build the file

1. **Fill the keys.** Use `references/blueprint-template.md`. Every key stays, even when the value is `Unknown`. Quote every value in double quotes so the front matter parses as YAML.
2. **Write the hypothesis.** "If we build X for Y, they will Z. Proven when: <one measurable condition>."
3. **Lock scope.** Max 3 features. Each gets 1 to 3 acceptance criteria a person or script can check. Everything cut goes in Parked with a one-line reason, or in Out of scope. Never drop a feature unnamed.
4. **Write the checklist.** 5 to 12 tasks tagged Brain (gather inputs), Blueprint (lock scope), or Build (make and ship), in that order. Each task has a status and a `Done when:` line. Each Build task has a `Builds:` line with the Scope feature numbers it delivers. The last task ships the deliverable. **Big build** (a login, a database, or more than one screen): include a Blueprint task to pick the layout, a Blueprint task to map the data and tools, a first Build task for the base (login, database, tests; its `Builds:` is `none`), then one Build task per feature.
5. **Confirm.** Show the file. Change what the user corrects. Then save it at the repo root as `<slug>-blueprint.md`. With no repo, ask where it goes.

See `references/example.md` for a filled file.

## Update mode

1. Never renumber IDs. Add new tasks at the end of their phase.
2. Keep ticked tasks and old decisions. Log each change in Decisions with a date and reason.
3. Move a cut feature to Parked. Never delete it.
4. Set `status` (key in the template) and `updated`.

## Rules

1. **One file is the truth.** No second plan or copy. Update it; never fork it.
2. **MVP first.** A feature that does not test the hypothesis goes to Parked.
3. **Binary checks.** Definition of done, acceptance criteria, and every `Done when` must be true or false. No "looks good".
4. **No padding.** Unknown fields say `Unknown: needs <what>`. Never guess numbers, users, or dates.
5. **Leverage check.** If the output is one-time, say so in Why.
6. **Plan, not build.** No tech stack, env vars, folder trees, or code steps. Those go in the `build-eval` Loop contract.
7. **Notion-safe Markdown.** Plain headings, native `- [ ]` checkboxes, no box art, no tables inside lists.

## Output

`<slug>-blueprint.md` (kebab-case slug): YAML front matter with 13 keys, then Brief, Checklist, Decisions, Research. Front matter keys map to tracker properties. `build-eval` reads these key and section names. Do not rename them.

**Done when:** every key has a value (quoted) or `Unknown: needs <what>`, scope has 3 features or fewer with acceptance criteria, every task has a phase, status, and `Done when`, every Build task has `Builds:`, the last task ships the deliverable, and the user confirmed the file.

## Pairs with

`build-eval` (grades tasks, ticks or blocks them) · `research-competitor` / `research-audience` (optional inputs) · `design-system` (UI builds) · your close-out routine (reads status and decisions)
