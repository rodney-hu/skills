# Design checks

Design standards live in the design skills. Use the owning skill's check as written. This file adds only what no design skill owns.

## Owned checks (use as written)

| Output | Standard | IDs |
|---|---|---|
| Funnel or landing page | `design-funnel` Done check, then `design-funnel/references/design-rules.md` "Check before handoff" | `D-FUN`, `D-RULES` |
| Design system (SKILL.md + DESIGN.md) | `design-system` Done check | `D-SYS` |
| Any UI built on a design system | `check-tokens.mjs` guard script, when the project has one | `D-TOKENS` |

If an owning skill is not installed, say so in the verdict and grade with the gap checks only.

## Gap checks

| ID | Check | Evidence |
|---|---|---|
| D1 | No horizontal scroll at 375px | 375px screenshot + `scrollWidth <= 375` |
| D2 | Hierarchy reads promise, then proof, then CTA | 375px and 1280px screenshots |
| D3 | Text contrast is 4.5:1 or more; body text 16px or more | axe or Lighthouse accessibility output |
| D4 | No console errors on load | browser console log |
| D5 | Lighthouse performance and accessibility are 90 or more (launch pages only) | Lighthouse JSON |
| D6 | Screenshots for this run are saved next to the verdict | file paths in the verdict |
| D7 | Interactive and asset integrity: no broken images (`naturalWidth > 0`), no dead primary CTA links, and primary button or form responds on click | browser check log + screenshot |

Judge the 375px screenshot first.

## Evidence recipe

Before spawning the reviewer, save raw evidence only (no builder commentary) into `.eval/rounds/<n>/`:
- `mobile-375.png` (375px viewport) and `desktop-1280.png` (1280px viewport).
- `console.log` (browser console output on load and after primary CTA click).
- `metrics.json` (`scrollWidth`, `innerWidth`, broken-image count, and CTA href/click check).
- `lighthouse.json` (launch pages only) and `tokens.log` (`check-tokens.mjs` output when present).
