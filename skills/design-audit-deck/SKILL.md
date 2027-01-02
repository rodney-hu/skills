---
name: design-audit-deck
description: "Turns a multi-change audit JSON payload into a self-contained offline HTML review deck with an optional clickable flow map, Approval Deck cards, Batch Diff Inspector, and sticky Copy Decision Prompt footer. Use when presenting multi-change audits (Notion, folders, skills, code, CRO, or UI) for human approval; not for running the audit itself (use skill-audit), grading project outputs (use build-eval), standalone static diagrams (use design-diagram), or building marketing pages (use design-funnel)."
---

# Design Audit Deck

Packages multi-change audit findings into one offline HTML file so reviewers inspect plain-language cards or batch diffs, toggle Approve or Skip with inline notes, and paste one structured Markdown decision block back into chat.

**Not for:** running domain or skill audits (`skill-audit`), grading milestone outputs (`build-eval`), standalone static diagrams (`design-diagram`), extracting brand tokens (`design-system`), or building marketing funnels (`design-funnel`).

## Step 1: Intake

Auto-discover findings from the current audit run before asking. Ask only for missing required items in one message.

| Input | Required | Notes |
|---|---|---|
| Audit findings | Yes | Structured findings from the completed audit (Notion, folders, skills, code, CRO, UI, or general) |
| Output HTML path | Yes | Destination `.html` file path (default to a scratch or project review folder) |
| Flow map | No | Up to 9 system nodes and connecting pipes with `green`, `yellow`, or `red` health |
| Theme override | No | `mode` (`dark` default or `light`) and `element` (`fire` default, `water`, `earth`, `air`, `aether`) |

Script and reference paths below are relative to this skill's directory.

## Step 2: Route

Load only the file needed for the current step.

| Need | Load |
|---|---|
| Drafting or validating the JSON payload | `references/payload-schema.md` |
| Reading or handling a pasted decision block | `references/copy-prompt-format.md` |
| Testing or demoing the generator with a fixture | `assets/sample-payload.json` |
| Rendering the offline HTML deck | `scripts/validate_payload.py` and `scripts/generate_deck.py` (uses `assets/deck-template.html`) |

## Step 3: Steps

1. **Structure the payload.** Read `references/payload-schema.md` and write the audit JSON file. Put human-readable impact and outcome copy in `meta.summary_bullets`, `title`, and `plain_summary`. Move paths, selectors, queries, diffs proofs, and exact commands into `technical_detail`.
2. **Validate before rendering.** Run:
   ```bash
   python3 scripts/validate_payload.py <payload.json>
   ```
   Fix every reported error and re-run until it exits `0` and prints `VALID:`.
3. **Generate the offline HTML deck.** Run:
   ```bash
   python3 scripts/generate_deck.py <payload.json> -o <output.html>
   ```
   Verify exit code `0` and confirm the output `.html` file exists.
4. **Hand off in plain language.** Share the generated `.html` path plus a short 2 to 3 line summary (health score, counts by bucket, and one prompt to open the file, review, and paste back the copied decision block). Do not dump raw technical diffs or full tables into chat.
5. **Execute returned decisions.** When the user pastes back the Markdown block defined in `references/copy-prompt-format.md`, execute only the listed Approved IDs, honor every inline note, and leave Skipped and Pending items untouched.

## Rules

1. **Plain language up top.** Keep `title`, `plain_summary`, and `summary_bullets` free of raw regexes, stack traces, shell commands, and internal IDs; place technical proof inside `technical_detail` (collapsed by default).
2. **Validate first.** Never bypass `scripts/validate_payload.py` when building a deck.
3. **Offline self-contained output.** Keep zero external `<script src=` or `<link rel="stylesheet" href="http` dependencies in the generated HTML.
4. **Explicit blanks.** Represent intentional empty strings or `null` values directly in `diff.current` or `diff.proposed`; the template displays them as `(empty)` pills.
5. **Wait for explicit approval.** Generating a deck never authorizes applying the underlying audit changes.
6. **Public-safe fixtures.** Never place private paths, real workspace IDs, personal names, or secrets in this skill's templates, docs, or sample payload.

## Output

After generating the deck, reply with:

```text
Audit deck ready: <output.html>
Health: <score>/100 | Ready: <N> | Needs your call: <M> | Leave alone: <K>
Open the file in your browser, pick Approve or Skip (plus any notes), and click "Copy Decision Prompt" to paste your choices back here.
```

**Done when:** `scripts/validate_payload.py` exits `0`, `scripts/generate_deck.py` exits `0` and writes a self-contained `.html` file containing the validated payload, and the reply provides the file path and 3-line summary above without dumping technical diffs into chat.

## Pairs with

`skill-audit` (produces skill audit findings) · `build-eval` (grades outputs and evaluates decks) · `design-diagram` (standalone static schematics) · `design-system` (token systems) · `design-funnel` (landing pages)
