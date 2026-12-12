---
name: build-blueprint
description: "Turns a raw idea into one project source of truth: a <slug>-blueprint.md with fixed tracker keys, an MVP brief, a phase-tagged checklist with Done-when conditions, decisions, and research links. Agents read it, and it pastes into Notion or any tracker. Use when \"I have an idea\", \"blueprint this\", \"flesh this out\", or starting a build project; not for grading outputs or eval loops (use build-eval) or campaign plans (use gtm-campaign-brief)."
---

# Build Blueprint

Turns a raw idea into one file that every agent and tracker reads: `<slug>-blueprint.md`. It plans the project. It does not build it.

**Not for:** grading an output or running an eval loop (use `build-eval`), a marketing campaign plan (use `gtm-campaign-brief`), closing out a session or writing build logs (use your close-out routine), design tokens (use `design-system`), deep competitor or audience research (use `research-competitor` or `research-audience`).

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
| Idea is fuzzy or has more than 3 features | Push back first: "Which one, if it worked, would make the others irrelevant?" Then Step 3 |
| Market check = yes | 3 to 5 searches (Firecrawl first; web search if Firecrawl is not available): who solves this today, what users complain about. Write one verdict line in Research. Go deeper with `research-competitor` |
| Blueprint already exists | Update it in place (Update mode below) |

## Step 3: Build the file

1. **Fill the keys.** Use `references/blueprint-template.md`. Every key stays, even when the value is `Unknown`. Quote every value in double quotes so the front matter parses as YAML.
2. **Write the hypothesis.** "If we build X for Y, they will Z. Proven when: <one measurable condition>."
3. **Lock scope.** Max 3 features. Each gets 1 to 3 acceptance criteria a person or script can check. Everything cut goes in Parked with a one-line reason.
4. **Write the checklist.** 5 to 12 tasks tagged Brain (gather inputs), Blueprint (lock scope), or Build (make and ship), in that order. Each task has a status and a `Done when:` line. Each Build task has a `Builds:` line with the Scope feature numbers it delivers. The last task ships the deliverable.
5. **Confirm.** Show the file. Change what the user corrects. Then save it at the repo root as `<slug>-blueprint.md`. With no repo, ask where it goes.

See `references/example.md` for a filled file.

## Update mode

1. Never renumber IDs. Add new tasks at the end of their phase.
2. Keep ticked tasks and old decisions. Log each change in Decisions with a date and reason.
3. Move a cut feature to Parked. Never delete it.
4. Set `status` (key in the template) and `updated`.

## Rules

1. **One file is the truth.** No second plan, summary, or copy. Update the file; never fork it.
2. **MVP first.** A feature that does not test the hypothesis goes to Parked.
3. **Named, not dropped.** Every cut feature appears in Parked or Out of scope.
4. **Binary checks.** Definition of done, acceptance criteria, and every `Done when` must be true or false. No "looks good".
5. **No padding.** Unknown fields say `Unknown: needs <what>`. Never guess numbers, users, or dates.
6. **Leverage check.** If the output is one-time and not reusable, say so in Why.
7. **Plan, not build.** No tech stack essays, env vars, folder trees, or code steps. Those go in the `build-eval` Loop contract.
8. **Notion-safe Markdown.** Plain headings, native `- [ ]` checkboxes, short lines, no box art, no tables inside lists.

## Output

One file: `<slug>-blueprint.md` (slug = kebab-case project name). YAML front matter with the 13 fixed keys, then four sections in this order: Brief, Checklist, Decisions, Research.

To track it: paste the body into a Notion page or any tracker; the front matter keys map to properties (project → title, status, deliverable, definition of done, owner, tags). `build-eval` reads these key and section names. Do not rename them.

**Done when:** every front matter key has a value or `Unknown: needs <what>`, scope has 3 features or fewer and each has acceptance criteria, every checklist task has a phase, a status, and a `Done when`, every Build task has a `Builds:` line, every front matter value is quoted, the last task ships the deliverable, and the user confirmed the file.

## Pairs with

`build-eval` (grades each task against its Done when and Accept lines, then ticks or blocks it) · `research-competitor` / `research-audience` (optional inputs) · `design-system` (UI builds) · your close-out routine (updates checklist status and decisions after each session)
