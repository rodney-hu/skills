# Section library

Tested blocks to build pages from. Compose a page from these instead of inventing layouts. Each block has 2 to 3 variants (A, B, C) in Tailwind markup, using the style tokens as CSS variables.

## Use

1. Pick blocks for the page from the recipe below, in order.
2. Pick one variant per block. Same variant family on a page (A with A) keeps it consistent.
3. Convert: JSX uses `className` and `{CONTENT.x.y}` for each `{{x.y}}`. HTML keeps `class` and renders `{{x.y}}` from `CONTENT`.
4. Alternate section backgrounds (`--bg`, `--surface`) per `../design-rules.md`.
5. Each block lists its `CONTENT` slots. Add them to the page's CONTENT object.

## Tokens

Set on `:root` from the style input (`../style-tokens.md`): `--bg --surface --border --text --muted --accent --accent-fg --radius`, plus `--font-heading --font-body`.

## Blocks

| File | Blocks |
|---|---|
| `hero.md` | hero (3), nav (1) |
| `capture.md` | email opt-in form (2), thank-you steps (1) |
| `proof.md` | stats (1), quotes (2), logos (1) |
| `offer.md` | how it works / days (2), what's inside (2), author (1), pricing (2), guarantee (1) |
| `close.md` | FAQ (1), final CTA (2), footer (1) |
| `media.md` | video (1), calendar (1) |

## Recipes

| Page | Blocks, in order |
|---|---|
| Opt-in | hero-B, bullets (hero-B), quotes, footer |
| Thank-you | thank-you steps, footer |
| Challenge / offer page | hero-A, how-it-works, quotes, author, final CTA-A, footer |
| VSL bridge | hero-C, video, quotes, final CTA-B, footer |
| Booking | video, stats, calendar, footer |
| Sales page | hero-A, how-it-works, what's inside, quotes, pricing, guarantee, FAQ, final CTA-B, footer |
