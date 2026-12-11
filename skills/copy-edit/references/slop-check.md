# Slop check

Run after every Humanize, Polish, or Point edit, **after** the root rules' 5-line score. Answer pass or fail. Fix any fail before you return.

## Edit checks
1. No new claims, stats, quotes, examples, or opinions were added. No qualifier ("most", "starting at") was dropped.
2. Strong human lines were left alone, not rewritten to match.
3. Cuts match the amount of slop. Character was not squeezed out.
4. Every generic sentence passed the portability test or was cut.
5. Missing sources are flagged `[NEED: ...]`, not invented.

## Extra patterns
6. No extra banned words or filler from `humanize-rules.md`.
7. No negation lists, trailing pile-ons, colon reveals, self-answered questions, stock openers, or faux insight.
8. No metadiscourse, synonym cycling, stiff linkers, false ranges, or summary endings.
9. Headings in sentence case; prose where prose reads better.

## Output
10. Full edited text plus a short **What changed** list (point edits: changed lines only).
11. Detect mode: each pattern has a quoted line and a short fix. No rewrite, no % score, no claim about who wrote it.
