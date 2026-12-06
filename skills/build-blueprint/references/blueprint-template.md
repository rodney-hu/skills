# Blueprint template

Copy this exactly. Keep every key and heading. Replace `<...>`. Write `Unknown: needs <what>` for anything not known.

## Front matter keys

| Key | Value |
|---|---|
| `project` | Name of the artifact, a noun ("Invoice Chaser Bot"), not a task |
| `slug` | kebab-case project name; also the file name |
| `one_line` | What it is and who it is for, under 20 words |
| `status` | `Not Started`, `In Progress`, `Blocked`, or `Done` |
| `deliverable` | The artifact and where it lives when done |
| `definition_of_done` | One binary sentence: the artifact exists, opens, and passes the proof |
| `owner` | Person accountable |
| `tags` | Short list for filtering (area, client, lane) |
| `hypothesis` | If we build X for Y, they will Z |
| `success_metric` | One measurable condition that proves the hypothesis |
| `repo` | Link or `none` |
| `updated` | YYYY-MM-DD of the last edit |

## File

```markdown
---
project: <name>
slug: <kebab-name>
one_line: <under 20 words>
status: Not Started
deliverable: <artifact> at <location>
definition_of_done: <one binary sentence>
owner: <name>
tags: [<tag>, <tag>]
hypothesis: If we build <X> for <Y>, they will <Z>
success_metric: <one measurable condition>
repo: <link or none>
updated: <YYYY-MM-DD>
---

# <project>

## Brief

### Why
<The problem, who has it, and what changes when it is solved. 2 to 4 lines. Flag it if the output is one-time.>

### Scope (MVP, max 3)
1. **<Feature>**: <what it does, one line>
   - Accept: <binary check>
   - Accept: <binary check>
2. **<Feature>**: <one line>
   - Accept: <binary check>

### Parked
- <Feature>: <why it waits>

### Out of scope
- <What will not be built in this version>

### Constraints
- <Time, budget, tools, people>

### Risks (max 3)
- <Risk>: <mitigation>

### Human checkpoints
- <Decision or approval the owner must make before a step>

## Checklist

- [ ] B1 Brain: <task> | Ready
  - Done when: <binary condition>
- [ ] P1 Blueprint: <task> | Ready
  - Done when: <binary condition>
- [ ] D1 Build: <task> | Ready
  - Done when: <binary condition>
- [ ] D2 Build: Ship <deliverable> | Ready
  - Done when: <definition_of_done is true>

## Decisions

- <YYYY-MM-DD>: <decision>. Why: <reason>.

## Research

- <Link or file>: <what it shows>
- Market check: <verdict in one line, or "skipped">
```

## Checklist status

| Status | Write as |
|---|---|
| Ready | `- [ ] ID Phase: task \| Ready` |
| In progress | `- [ ] ID Phase: task \| In progress: <who>, <date>` |
| Blocked | `- [ ] ID Phase: task \| Blocked: <what it waits on>` |
| Done | `- [x] ID Phase: task \| Done: <who>, <date>` plus `- Evidence: <link or result>` |

IDs: B = Brain, P = Blueprint, D = Build. Never renumber; add new tasks at the end of their phase.
