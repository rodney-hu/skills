# Extract or create the tokens

Load for stop 1 and 2. Ends with a filled token set ready for `package-templates.md`.

## URL mode

1. **Scrape.** Firecrawl first: `firecrawl_scrape` with `formats: ["branding", "html"]`. `branding` gives colors, fonts, and spacing; `html` gives CSS variables and font links.
   - **Fallback (no Firecrawl):** fetch the HTML and every linked stylesheet. Read `:root` custom properties, `@font-face` and Google Fonts links, and utility tokens. If a browser is available, read computed `backgroundColor`, `color`, `fontFamily`, `fontSize`, `borderRadius`, and `padding`/`gap` on `body`, `h1`, the main button, nav, and a card.
2. **Map** what you found to the token set below. Never invent an observed value.
3. **Fill the gaps.** Marketing pages often lack status colors or a mono font. Derive them so they pass contrast, and mark each one `(inferred)`. Default mono: `JetBrains Mono (inferred)`.
4. **Tone tags** come from the real headline and button copy and the layout density, not from guesses.
5. **Provenance:** source URL and date go in DESIGN.md under `## Source & Provenance`, with the observed vs inferred list.

URL + brief: extract first, then apply the brief as overrides, and list each override in Source & Provenance.

## Brief mode

1. **One concrete sentence** for the look: surface, ink, accent order, rhythm. No lone adjectives.
2. **Palette discipline:** 1 surface, 1 text, 1 primary, 1 secondary, 3 status (success, warning, danger), 1 neutral.
3. **Type:** at most 3 families (primary, display, mono), a 6-step scale, weights.
4. **Voice:** 3 to 8 tone traits, 6 Do rules, 6 paired Don't rules specific to this look.

## Token set

| Token | What it is |
|---|---|
| `surface` | Page background |
| `text` | Main body ink |
| `primary` | Main brand or button fill |
| `secondary` | Supporting surface or accent |
| `success`, `warning`, `danger` | Status colors |
| `neutral` | Borders, muted text |
| Fonts | primary (body), display (headings), mono |
| Type scale | e.g. `14/16/18/24/32/40`, or what was observed |
| Weights | e.g. `400, 500, 600, 700` |
| `rounded` | `sm`, `md` |
| `spacing` | baseline grid, e.g. `4/8/12/16/24/32` |

## Contrast gate

Compute WCAG relative luminance (formula in `assets/check-tokens.template.mjs`):
- `text` on `surface` ≥ 4.5:1
- Button label (`#FFFFFF` or `#111827`) on `primary` ≥ 4.5:1
- If there are several surface tiers (page, panel, recessed), check every text color on every tier

If a pair fails, change the token and note it in Source & Provenance.
