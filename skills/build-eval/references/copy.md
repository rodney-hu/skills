# Copy checks

Copy standards live in the copy skills. Use the owning skill's check as written. This file adds only what no copy skill owns.

## Owned checks (use as written)

| Output | Standard | IDs |
|---|---|---|
| Any prose | Your root writing rules (anti-slop), when the project has them | `C-ROOT` |
| Any edited or final prose | `copy-edit/references/slop-check.md`, Edit checks and Extra patterns (items 1 to 9) | `C-SLOP1` to `C-SLOP9` |
| Offer, pricing, packages | `copy-offer` Done check | `C-OFFER` |
| Funnel copy: lead magnet, EEC, pages, sequences | `copy-asset/references/checklist.md`: the section for the asset (Offer, EEC, Sequences, Pages) plus Every asset | `C-FUN-<section>.<n>` |
| Social posts, hooks, threads | `copy-social` Rules (1 to 8) | `C-SOC` |
| Cold email | `copy-outreach` rules for the angle used | `C-COLD` |

If an owning skill is not installed, say so in the verdict and grade with the gap checks only.

## Gap checks

| ID | Check | Evidence |
|---|---|---|
| C1 | A reader gets the point in 5 seconds: the headline or first line states the outcome | reviewer reads only the headline or first line |
| C2 | One call to action per asset; it can repeat but never splits | reviewer counts CTA targets |
| C3 | Every claim has a number, example, or named source next to it | reviewer lists each claim and its backing |
| C4 | No placeholder left unflagged: every `[PLACEHOLDER]` or `[NEED: ...]` is listed for the user | grep for `[` + reviewer |
| C5 | Written for the named reader in the brief, in their words | reviewer vs the brief's audience line |
| C6 | Specificity swap test: replacing the brand or offer name with a competitor breaks the core claim | reviewer tests headline and primary proof block |

## Evidence recipe

Before spawning the reviewer, save raw evidence only (no builder commentary):
- The exact draft file or URL text snapshot.
- The brief's First user / audience line (from the blueprint or input brief).
- Raw `grep` output for `[` placeholders in the draft.
