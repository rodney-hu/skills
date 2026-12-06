# Reading the blueprint

Input: `<slug>-blueprint.md` plus a task ID (`D1`) or a phase (`Brain`, `Blueprint`, `Build`). The format comes from `build-blueprint`.

## Turn lines into checks

| Blueprint line | Check ID | When |
|---|---|---|
| Checklist task `Done when: ...` | `T-<task id>` | Always, for each task graded |
| `Accept: ...` under a Scope feature | `A-<feature #>.<n>` | When the task builds that feature (match by name; ask if unclear) |
| Front matter `definition_of_done` | `DOD` | Only when grading the last task, or the whole Build phase |
| Out of scope and Parked | part of `K3` | Always: nothing from these lists was built |

A phase grades every task tagged with it, in order.

Copy each line word for word into the check. Do not reword a blueprint line to make it testable. If a line is not yes/no, mark it FAIL with "not testable" and put the fix in Needs user. The fix happens in the blueprint, through `build-blueprint`.

## Unknowns

A field that says `Unknown: needs <what>` is not a check. List it under Needs user.

## Write back

Change only the graded task's line, as Step 5 of SKILL.md shows. Keep its ID and title. Update `updated:` in the front matter to today. Change nothing else in the file.
