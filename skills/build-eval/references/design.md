# Design checks

Design standards live in the design skills. Use the owning skill's check as written. This file adds only what no design skill owns.

## Owned checks (use as written)

| Output | Standard | IDs |
|---|---|---|
| Funnel or landing page | `design-funnel` Done check, then `design-funnel/references/design-rules.md` "Visual check (browser, 375px and 1280px)" | `D-FUN`, `D-RULES` |
| Design system (SKILL.md + DESIGN.md) | `design-system` Done check | `D-SYS` |
| Any UI built on a design system | `check-tokens.mjs` guard script, when the project has one | `D-TOKENS` |

## Gap checks

| ID | Check | Evidence |
|---|---|---|
| D1 | No horizontal scroll at 375px | 375px screenshot + `scrollWidth <= 375` |
| D2 | Visual hierarchy leads with the main promise, supports it (proof, concrete bullets, or working preview where present), and surfaces the primary CTA clearly without burying it | 375px and 1280px screenshots |
| D3 | Text contrast is 4.5:1 or more; body text 16px or more | axe or Lighthouse output (launch pages), or `check_funnel.py` contrast pass + computed `bodyFontSize >= 16px` in `metrics.json` (local drafts and mockups) |
| D4 | No console errors on load | browser console log |
| D5 | Lighthouse performance and accessibility are 90 or more (launch pages only) | Lighthouse JSON |
| D6 | Interactive and asset integrity: no broken images (`naturalWidth > 0`), no dead primary CTA links, and primary button or form responds on click | browser check log + screenshot |
| D7 | Funnel pages: the custom part is clearly visible in the 375px and 1280px screenshots (not a thin or faint decoration) and uses one effect from `design-funnel/references/motion.md` | screenshots + the motion class or code named in the handoff |
| D8 | Funnel pages: the style is not the default tokens (`--accent:#1f4fd8` with system fonts) unless the user asked for "default style" | `:root` tokens + the handoff's style source |

Judge the 375px screenshot first.

On pages without real proof yet (e.g. a new opt-in or waitlist where fake proof is banned), D2 passes when the first screen reads promise, concrete outcomes or preview, then CTA (or promise, CTA, then custom part when the layout recipe puts the form on screen 1).

## Evidence recipe

Save these as raw evidence in `.eval/rounds/<n>/`:
- `mobile-375.png` (375px viewport) and `desktop-1280.png` (1280px viewport).
- `console.log` (browser console output on load and after primary CTA click).
- `metrics.json` (`scrollWidth`, `innerWidth`, broken-image count, and CTA href/click check).
- `scope.log` (target folder listing plus `git status --short` when in a repo, for `K3`).
- `check-draft.log` and `check-final.log` (`check_funnel.py` stdout, for funnel pages).
- `lighthouse.json` (launch pages only) and `tokens.log` (`check-tokens.mjs` output when present).
