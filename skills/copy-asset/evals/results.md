# copy-asset eval results

Five prompts in `evals.json`, one fictional brand (Steady Paws). Outputs were written by a fresh agent following the skill, then graded by a separate read-only `eval-reviewer` against each eval's assertions, the build-eval copy gap checks (C1 to C6), the root no-slop rules (C-ROOT), and a gap-leak check (missing material shown to the reader).

| Run | Skill version | Score | Verdict |
|---|---|---|---|
| Baseline | before tuning | 58/78 (74%) | FAIL |
| Round 1 | rules, timing, gap handling | 66/78 (85%) | FAIL |
| Round 2 | contrast forms, story-fact rule | 71/78 (91%) | FAIL |
| Round 3 | prevalence, sayings, cost figures | 67/78 (86%) | FAIL |
| Round 4 (evals 2, 4, 5 only) | hard testimonial rule, run-up phrases in `validate` | 42/51 (82%), adds a new C-FEEL check | FAIL |

`eec_tools.py validate` passed in every run (exit 0).

What the tuning fixed for good: gap leaks to the reader ("I don't have stories yet"), missing send timing, topic-only headlines, invented reader facts, and a fake-contrast line the welcome playbook used to invite.

Round 4 result on the 2 target checks:
- Invented customer feelings (A5.5): PASS. Cart Email 4 now states "312 students have joined." and puts `[NEED: testimonial quote ...]` on its own line.
- The named run-ups ("Here is the cost of waiting:", "Here's something I learned"): gone, and `validate --copy` now catches them.
- Still FAIL: the grader's new C-FEEL check (reader feelings stated as fact) and other sayings ("You already have what you need", "If not, I hope the course helped"). Two of those came from the skill's own wording; fixed after round 4, not yet re-run.

Round 3 notes (kept for history):
- A5.5: cart Email 4 keeps adding a claim about what the 312 students felt.
- C-ROOT: the writer agent still produces closing sayings and run-ups ("Here is the cost of waiting:").
- C3 and C6: grader strictness on unbacked general claims and the competitor swap test varies by run.

Saved outputs: `runs/baseline/` (before), `runs/after/` (round 3), `runs/round4/` (evals 2, 4, 5).
