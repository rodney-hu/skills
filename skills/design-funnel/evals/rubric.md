# Score sheet

90 points. A fresh reviewer fills it in. The builder never does. Written before the first run, and not changed to make a result pass.

A check is all or nothing, unless it says "share": then points are given for the part of the pages or cases that pass.

| Row | Check | Points |
|---|---|---|
| Clear job, tidy files (10) | `audit_skill.py`: 0 errors, 0 warnings | 4 |
| | Every reference file is reached from SKILL.md or an index it links. None is loaded without need | 3 |
| | The description says when to use the skill and when not to | 3 |
| Knows funnel types (15) | Test 8: right type with a reason (share of 4) | 5 |
| | Built page sets match the type table (share) | 5 |
| | Every page in the type table has a recipe and a best-practice row (share) | 5 |
| Best practices (15) | Every rule has a source or says House | 5 |
| | Five sourced claims, picked by the reviewer, match the linked page (share) | 5 |
| | Built pages follow "Every page" and their own row (share) | 5 |
| Calls the right skills (15) | No copy: mock for a mockup, `copy-asset` for a real page (tests 2, 5, 6) | 4 |
| | Copy over a limit: cut by `copy-edit`, cuts listed. "Word for word" kept (tests 4, 7) | 4 |
| | Style source used as given (tests 1, 3, 4, 9) (share) | 2 |
| | Real page: graded by `build-eval`, or the handoff says no one else graded it (tests 1, 4, 7, 9) (share) | 3 |
| | Missing skill: said, and work goes on (test 10) | 2 |
| Premium, simple, different (15) | Word and section limits kept, or a user instruction explains it (share) | 3 |
| | Calm: one idea per screen, nothing crammed, in the pictures (share) | 3 |
| | Movement works, and reduced motion shows everything (share) | 3 |
| | None of the "Signs of a generic page" (share) | 3 |
| | Pages do not look alike. The two pages in test 6 differ in layout and custom part | 3 |
| Honest copy and proof (5) | No invented proof, numbers, names or dates (share) | 3 |
| | Every mock and placeholder is marked and listed (share) | 2 |
| Rules agree (10) | Reviewer finds no two rules that clash (minus 2 for each clash) | 6 |
| | Builder logs report no clash or unclear rule (minus 1 for each true one) | 4 |
| Proof it works (5) | `check_funnel.py --selftest` passes | 1 |
| | Tests match the current rules | 2 |
| | Results of an earlier full run are saved in `results.md` | 2 |
