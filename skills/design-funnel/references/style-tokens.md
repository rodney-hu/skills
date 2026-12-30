# Style tokens

Turn whatever style input you have into the same small token set, then build with it.

## Token set

Write the tokens once on `:root` (a `<style>` block in HTML, an inline style block in JSX). These are the required names (you may add `--font-mono` when the second font is monospace). Blocks, templates, and `scripts/check_funnel.py` read them. Write colors as hex, also when the source uses RGB or HSL, so the script can check contrast. The style has a second corner size: `--radius` is the button's, write the other as a plain value.

```css
:root {
  --bg:#fbfbfa; --surface:#f1f2f1; --border:#dcdfdd; --text:#16181d; --muted:#5a5f68;
  --accent:#1f4fd8; --accent-fg:#ffffff; --radius:10px;
  --font-heading:system-ui; --font-body:system-ui;
}
```

These values are the default only when the user says "default style": light, quiet, one blue. `--accent-fg` is the text color on the button: white or near-black, whichever passes 4.5:1.

## Sources, in priority order

| Input | How to read it |
|---|---|
| Design system (`design-system` DESIGN.md, tokens CSS, or Tailwind preset) | Use its tokens as is. Map names onto the set above. Do not bring in new colors: no button text color given, use its ink or its white, whichever passes 4.5:1 |
| Inspiration URL | `firecrawl_scrape` with `branding` and `screenshot` formats. The two disagree: the screenshot wins. Fallback: WebFetch the page and read CSS colors and fonts, or ask for a screenshot |
| Screenshot | Read colors, type style, and corner shape by eye. Name the hexes you pick |
| Plain description ("warm, calm, light, serif headlines") | Pick tokens that match. State your picks in the handoff |
| Nothing | Run `design-system/references/design-menu.md` (`SKILL.md` Step 4.2). Use the chosen brand `DESIGN.md` as a design system, and the chosen style as a style reference (below) |
| A style name only (bento, cosmic, editorial) | A style reference, not a palette. Offer 3 brands for the colors once (`design-system/references/design-menu.md`). Skipped, or nobody can answer: follow "Style only" there |
| A library brand name only (stripe, linear.app) | Its `design-system/references/awesome-design-md/<name>/DESIGN.md` is the design system. Offer 3 styles once (`design-system/references/design-menu.md`). Skipped, or nobody can answer: follow "Brand only" there |
| "default style" (the user's words) | The default above, as it is |

Copy the look, never the brand: no logos, product names, or images from an inspiration site.

A style you pick from a description starts from the subject. Take colors from the offer's own world (sea, paper, steel, clay), not from a stock palette.

## Combining a style reference with a design system

When the user gives both a brand design system (material) and a visual style reference or category guide (mold: editorial, bento, brutalist, etc.):
- **Brand design system wins on material:** colors, typography, corner radius (buttons and cards), and contrast pairs. Ignore sample hexes and fonts from the style reference.
- **Style reference wins on visual grammar:** grid structure, card/border framing, spacing density, and surface treatment.
- **`layouts.md` still wins on funnel shape:** first-screen composition, scroll flow, and CTA placement.

## Dark themes

```css
--bg:#101114; --surface:#191b1f; --border:#2b2e34; --text:#f3f3f1; --muted:#a3a7ae;
```

Keep the accent, then check it again: text on `--accent` and accent-colored text in the custom part both need 4.5:1.

## Colors nobody gave you

Work these out from the given ones. This does not count as adding a color. `--border`: the text color mixed 12% into the background, as hex. `--muted`: the text color mixed into the background, still 4.5:1 or more. `--surface`: the text color mixed 4% into the background.
Validation errors: use `--text` with a 2px border and your heading weight for alert text (avoid adding a third font weight) unless the style input gives an error token; never invent an extra hex.

## Templates

When a template has extra variables, map the token set onto them. Leave the template's layout alone.
