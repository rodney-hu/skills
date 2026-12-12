# Reading the blueprint

Input: `<slug>-blueprint.md` plus a task ID (`D1`) or a phase (`Brain`, `Blueprint`, `Build`). The format comes from `build-blueprint`.

## Turn lines into checks

| Blueprint line | Check ID | When |
|---|---|---|
| Checklist task `Done when: ...` (the indented line under the task) | `T-<task id>` | Always, for each task graded |
| `Accept: ...` under a Scope feature | `A-<feature #>.<n>` | For each feature number in the task's `Builds:` line. No `Builds:` line: match by name, and ask if unclear |
| Front matter `definition_of_done` | `DOD` | Only when grading the last task, or the whole Build phase |
| Out of scope and Parked | part of `K3` | Always: nothing from these lists was built |
| Front matter `first_user` and `success_metric` | anchor for `K1` | Always |

A phase grades every task tagged with it, in order.

Copy each line word for word into the check. Do not reword a blueprint line to make it testable. If a line is not yes/no, mark it FAIL with "not testable" and put the fix in Needs user. The fix happens in the blueprint, through `build-blueprint`.

## Unknowns

A field that says `Unknown: needs <what>` is not a check. List it under Needs user.

## Write back

Change only the graded task's line (Step 5 of SKILL.md), plus two front matter keys:

- `updated`: today.
- `status`: `In progress` after the first task is ticked. `Blocked` when you block the next open task. `Done` when the last task is ticked and `DOD` passed.

Keep the task's ID and title. Change nothing else in the file.
