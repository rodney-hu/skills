---
name: close-loop
description: 'Closes a build session in Notion: checks off or blocks Shared checklist items with evidence, writes a plain-language Build Logs row a non-technical reader can follow, records decisions, and flags GTM Portfolio packaging. Use when "close the loop", "close out", "log this session", or "wrap up" after anything was built, shipped, or decided.'
---

# Close the Loop

> **Config:** values in `{{DOUBLE_BRACES}}` come from `config.local.md` in this skill's folder. If it is missing, copy `config.example.md` to `config.local.md` and fill it in.

Notion holds project memory and the Shared checklist. Claude Code executes and keeps command-level steps locally. This skill moves what a session claimed, shipped, and decided into Notion so two readers can follow it: the next agent, and a smart person who has never seen the project (a client, a hiring manager, a partner). It implements the Front Door's Shared checklist protocol and Build Workflow stages 5 to 7.

## Read first

1. Fetch the Agent Front Door: {{AGENT_FRONT_DOOR_URL}} (see "Shared checklist protocol").
2. Fetch the Build Log Template: {{BUILD_LOG_TEMPLATE_URL}}. It owns the log's properties, page structure, and plain-language rules. Follow it; do not restate it from memory.
3. Load the live schemas of Active Projects (`{{ACTIVE_PROJECTS_DS}}`) and Build Logs (`{{BUILD_LOGS_DS}}`) before writing any property.
4. Fetch the project page again. Read the Brief, Shared checklist, Decisions, and its latest Build Logs rows as they are now, not as cached at session start.

If any read fails, do not write from memory or cached state. Return a clearly UNSAVED block with the target item, evidence, and proposed update, and report **COMPLETED LOCALLY, NOT SYNCED** for finished work.

## Steps

### 1. Establish what actually happened

Do not ask Rodney to summarize. Derive it from the session, then confirm.

- What shipped: the artifact that now exists and can be opened, run, sent, or inspected.
- What changed: files, commits, configs, records. Link them.
- Validation actually run, observed results, and what remains untested.
- Decisions made and why.
- Issues found but not fixed.
- Why it matters to someone outside the project: money, time saved, risk removed, or proof of skill.

If nothing inspectable was produced, say so. Research and planning alone are not Done.

### 2. Find the project

Search Active Projects by artifact and purpose, not title alone. If none exists and the work is a named artifact a stranger could inspect, propose a new row (Project Name, Deliverable, Definition of Done, Domain, Lane) and wait for Rodney's approval. Never create one silently. If the work does not qualify as a project, write nothing to Notion and say so.

### 3. Reconcile this session's checklist items

For each item this session claimed:

- **Done when is true:** check the box. Record the actual completing agent (Claude Code), the actual time, an inspectable output or link, observed validation, and untested limits. Never invent a test, owner, date, or source.
- **Not finished:** leave unchecked. If blocked, state the dependency, approval, or verification needed. If pausing available work, return it to Ready with a short handoff. In both cases, explicitly release the claim.
- Re-read the page before each write. Patch only that item. Do not touch other agents' claims or items.
- Items needing Rodney's approval stay Blocked on him. Completing a draft does not authorize publication, outreach, pricing, template activation, or evidence verification.
- If no checklist exists or imported state is uncertain, reconcile authorized scope against actual artifacts first. Do not invent a checklist, and do not add items beyond the authorized scope without asking.

Do not mark the project Done because every box is checked. Set `Status = Done` only when the Definition of Done is true and the artifact opens, with validation evidence.

### 4. Create the Build Logs row

One row per session in Build Logs (`{{BUILD_LOGS_DS}}`). Do not append logs to the project page.

- Fill every property and the page body exactly as the Build Log Template says. Set **Project** to this Active Projects row.
- **Write the top for a stranger.** The short version, How we know it works, and Decisions made use plain words: no file names, commit IDs, tool names, internal project names, or unexplained acronyms. If a term must stay, explain it in brackets right after it.
- **Everything technical goes in the Technical detail toggle**: files, commits, raw validation, provenance. Agents read that part.
- **Stranger test before saving.** Re-read the short version as someone who has never heard of the project or Rodney's system. If a word only makes sense from inside the project, rewrite it. Then check: can that reader say what happened and why it matters? If not, rewrite.
- Link checklist items by their wording. Do not copy the checklist.
- No raw command output, chat transcripts, or implementation backlogs.
- Never rewrite earlier logs. Older logs written on project pages stay where they are.

### 5. Record durable decisions

Add each under `## Decisions` on the project page: the decision, reason, source or trade-off, date, and agent. Link it from the log's Decisions made section.

### 6. Verify every write

Fetch the new Build Logs row and the project page again. Confirm the row's properties and Project link, the checkbox state, claim or release text, decisions, and links are as intended. Only then report success.

### 7. Package proof (canonical routine; the only place a My Portfolio row is created)

Active Projects is the private workroom. My Portfolio is the public showroom. One project has one row in each, linked both ways. Never merge them and never copy the workroom into the showroom.

Only when the Definition of Done is true, the artifact opens, and Lane = Proof. Pipeline and Visibility lanes get no portfolio row. Spec demos never get their own row: on approval, add the demo as an anonymized example on the existing "Spec-Demo Email Course Funnel" row.

1. Ask whether to package. Do not package automatically.
2. Search My Portfolio by the Active Project relation first. Reuse a row if found.
3. On Rodney's yes, create one row from the "Portfolio Project Packaging (Before → System → After)" template ({{PORTFOLIO_PACKAGING_TEMPLATE_URL}}): Packaging Status = Drafted, Active Project = this row. Proof Metric is one plain sentence with no category prefix. Without a measured baseline, report demonstrated output, not invented improvement figures. Anonymize client names and strip private research, IDs and the self-score. The Build Logs short versions are good raw material here.
4. Set this row's Proof Project to the new row.
5. Add a checklist item "Package proof" here (Done when: Packaging Status = Packaged). Put leftovers (Loom, repo push, test-record cleanup) in the checklist too. Never use My Portfolio's Next Action or Tasks fields.
6. Extract reusable prompts or SOPs to Templates as Draft, and content angles to Idea Vault. Never create Content HQ rows.

## Rules

- Never write to the hidden legacy fields: Tasks, Goal, Progress, Due Date, Priority, Next Action.
- Never create a task row, tracker, database, or property. The Build Logs row from step 4 is the only row this skill creates without asking.
- Preserve unrelated content. Smallest targeted change.
- Never take over another session's claim.
- Write to Notion, not chat. A summary pasted into chat is not a closed loop.

## Finish

One line naming what was written (items checked or released, Build Logs row added) and where, with the Build Logs row URL and the project row URL.
