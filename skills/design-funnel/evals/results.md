# Test results

Each round: fresh agents run the prompts in `evals.json`, a browser opens every page at 1280px and 375px, and a separate reviewer fills in `rubric.md`. The builder does not score.

| Row | Most | Round 1 | Round 2 | Round 3 |
|---|---|---|---|---|
| Clear job, tidy files | 10 | 10 | 10 | 10 |
| Knows funnel types | 15 | 14.4 | 14.4 | 15 |
| Best practices | 15 | 8.1 | 15 | 15 |
| Calls the right skills | 15 | 15 | 15 | 15 |
| Premium, simple, different | 15 | 14.6 | 11.6 | 12 |
| Honest copy and proof | 5 | 4.75 | 4.75 | 5 |
| Rules agree | 10 | 0 | 0 | 0 |
| Proof it works | 5 | 3 | 5 | 5 |
| **Total** | **90** | **69.9 (78%)** | **75.75 (84%)** | **77 (86%)** |

## Round 1, 2026-12-26

10 tests, 8 pages, 3 written replies. All pages: no console errors, no sideways scroll, main button on the first screen, nothing hidden with reduced motion.

What failed, and the fix:

- Nine pairs of rules clashed (challenge pages, example data, accent color, sticky height, thank-you steps, the final check, "word for word"). Each pair now says one thing.
- Three best-practice rules had no source and no "House" mark. Marked.
- One page let its scene slide over a headline. New rule in `design-rules.md` and `motion.md`.
- Two thank-you views did not say when the email comes. Now in `capture.md`.
- The checker gained `--verbatim`, `// MOCK ok`, a challenge type, and a limit for small views.

Limits of the runs: agents could not start a `build-eval` reviewer, ask questions, or deploy. Tests 5, 8 and 10 ran in one agent.

## Round 2, 2026-12-26

Same 10 tests, new agents, new reviewer. All 8 pages passed the browser check.

What failed, and the fix:

- Four pairs of rules clashed: button color shift against "opacity and transform only", the Bridge headline, the template's type line, and the template's fixed price and start time. The builder then read every file for more and fixed about 25 weak spots.
- Two default-style pages had nearly the same first screen. Side stage is no longer an easy pick.
- One sales page removed the space above three sections. New rule in `design-rules.md`.
- The challenge template had no thank-you view. It has one now.
- The checker now counts sections for each view in a file.

## Round 3, 2026-12-26 (last round)

Same 10 tests, new agents, new reviewer. The target was 86 (95%). It was not reached. Two rows lost all 13 points; every other row is full.

- Pages look alike (0 of 3): the pair in test 6 differs, but tests 1, 3 and 4 share one first screen: left headline, email box, empty right side.
- Rules agree (0 of 10): three clashes (links between views in JSX, one spacing step, footer link height) and five unclear rules in the builders' logs.

Fixed after this round and NOT scored again: a first-screen table in `layouts.md`, the three clashes, the five unclear rules, and `video.cta` in the checker.

## Rules check, 2026-12-26

Only the "Rules agree" row (10 points). Paper review, no pages built. A new reader each time, who did not see earlier scores. Every point found was fixed before the next pass.

| Pass | Jobs walked | Score | Found |
|---|---|---|---|
| 1 | 9 | 3 | 2 clashes, 3 unclear rules |
| 2 | 9 | 8 | 0 clashes, 2 unclear rules |
| 3 | 11 | 5 | 2 clashes, 1 unclear rule |
| 4 | 11 | 7 | 1 clash, 1 unclear rule |

Two more readers compared the rules value by value: 24 findings, then 12. All fixed. The two findings of pass 4 are fixed and NOT scored again. The other rows were not scored again, so the total above stays 77.

Biggest fixes: each layout names its first-screen block, later full pages get their own `pages.<type>` group, and the checker holds each page in a file to its own limits.

Still open: no line in `files/sales-copy.md` is over a limit, so test 7 does not test the list of long lines.
