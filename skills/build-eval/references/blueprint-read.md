# Reading the blueprint

Input: `<slug>-blueprint.md` plus a task ID (`D1`) or a phase (`Brain`, `Blueprint`, `Build`). The format comes from `build-blueprint`.

## Turn lines into checks

| Blueprint line | Check ID | When |
|---|---|---|
| Checklist task `Done when: ...` (the indented line under the task) | `T-<task id>` | Always, for each task graded |
| `Accept: ...` under a Scope feature | `A-<feature #>.<n>` | For each feature number in the task's `Builds:` line. Old file with no `Builds:` line: match by name, ask if unclear |
| Front matter `definition_of_done` | `DOD` | Only when grading the last task, or the whole Build phase |
| Out of scope and Parked | part of `K3` | Always: nothing from these lists was built |
| Front matter `first_user` and `success_metric` | anchor for `K1` | Always |

A phase grades every task tagged with it, in order.

Copy each line word for word into the check. Do not reword a blueprint line to make it testable. If a line is not yes/no, mark it FAIL with "not testable" and put the fix in Needs user. The fix happens in the blueprint, through `build-blueprint`.

## Unknowns

A field that says `Unknown: needs <what>` is not a check. List it under Needs user.

## Write back

Change only the graded task's line (SKILL.md Step 4), plus `status` and `updated` by the Status key in `build-blueprint/references/blueprint-template.md`. Keep the task's ID and title.
