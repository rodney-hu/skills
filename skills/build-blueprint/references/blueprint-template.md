# Blueprint template

Copy this exactly. Keep every key and heading. Replace `<...>`. Write `Unknown: needs <what>` for anything not known.

Quote every front matter value in double quotes. A bare colon inside a value breaks YAML (`"Unknown: needs a name"` is safe; `Unknown: needs a name` is not). Inside a value, use single quotes or none for inner quotes.

## Front matter keys

| Key | Value |
|---|---|
| `project` | Name of the artifact, a noun ("Invoice Chaser Bot"), not a task |
| `slug` | kebab-case project name; also the file name |
| `first_user` | One named person or group the output is for. Never "everyone" |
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
project: "<name>"
slug: "<kebab-name>"
first_user: "<one named person or group>"
one_line: "<under 20 words>"
status: "Not Started"
deliverable: "<artifact> at <location>"
definition_of_done: "<one binary sentence>"
owner: "<name>"
tags: [<tag>, <tag>]
hypothesis: "If we build <X> for <Y>, they will <Z>"
success_metric: "<one measurable condition>"
repo: "<link or none>"
updated: "<YYYY-MM-DD>"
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
  - Builds: <feature numbers from Scope, for example 1, 2>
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
| Done, graded | `- [x] ID Phase: task \| Done (eval <date>, <score>)`. `build-eval` writes this line |
| Done, by hand | `- [x] ID Phase: task \| Done (<who>, <date>)`. No score means not graded |

`Builds:` lists the Scope feature numbers a Build task delivers. `build-eval` uses it to pick the `Accept` lines to grade. Brain and Blueprint tasks do not need it.

**Status key.** `status` follows the checklist: `Not Started` until a task is ticked, `In progress` after the first tick, `Blocked` when the open task that is next in order is blocked, `Done` when the last task is ticked and `definition_of_done` is true. Whoever ticks a task (`build-eval` or the person) updates `status` and `updated` in the same edit.

IDs: B = Brain, P = Blueprint, D = Build. Never renumber; add new tasks at the end of their phase.
