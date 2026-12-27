# Section library

Tested parts to build pages from. They set spacing, slots, and behavior. The page's shape comes from `../layouts.md`, so move and resize parts to fit it. Do not stack them all centered.

## Use

1. Take the parts for the page from the recipe below, in order. Drop any part with nothing real to say. Given copy keeps its own order, and the layout can change a part's shape.
2. Convert: JSX uses `className` and `{CONTENT.x.y}` for each `{{x.y}}`. HTML keeps `class` and renders `{{x.y}}` from `CONTENT`. A page that will be deployed uses plain CSS with the same values (`../build-rules.md`).
3. Each file lists its `CONTENT` slots. Those are the only slot names. `../page-schemas.md` maps other names onto them.
4. Tokens: `--bg --surface --border --text --muted --accent --accent-fg --radius --font-heading --font-body` from `../style-tokens.md`.
5. `data-reveal` marks what fades up (`../motion.md`).

## Parts

| File | Parts |
|---|---|
| `hero.md` | hero (3), nav (1) |
| `capture.md` | email form (2), application form (1), thank-you steps (1), confirmed (1) |
| `story.md` | problem, why others fail, fit |
| `proof.md` | stats, quotes (2), logos |
| `offer.md` | steps (2), what's inside, bonuses, author, pricing (2), guarantee, checkout |
| `media.md` | video, calendar, episodes, quiz |
| `close.md` | FAQ, final CTA (2), footer |

## Recipes

The custom part (`../layouts.md`) goes on the main page, right after its first part or inside it. Small pages (thank-you, calendar, confirmed, checkout) need none. Limits are in `../design-rules.md`. For a course, modules go in steps-B. Use inside only for things that are not modules.

| Page | Parts, in order |
|---|---|
| Opt-in | hero-B, custom part, final CTA-B, footer |
| Waitlist | hero-A, custom part, final CTA-B with what early people get in `finalCta.subhead`, footer |
| Thank-you | thank-you steps, footer |
| Bridge / VSL | video, custom part, quotes, final CTA-A, footer |
| Calendar | calendar, footer |
| Confirmed | confirmed, footer |
| Webinar registration | hero-B, steps-A (three things they learn, with the custom part inside), author, final CTA-B, footer |
| Replay | video, final CTA-A, footer |
| Episode | episodes, final CTA-A, footer |
| Quiz or audit | quiz, result (in `media.md`), footer |
| Application | hero-C, custom part, fit, application form, footer |
| Demo request | hero-C, custom part, quotes, application form, footer |
| Challenge page | hero-B, steps-A with the custom part inside, quotes, author, final CTA-B, footer |
| Offer page | hero-C, custom part, inside, quotes, FAQ, pricing, footer |
| Sales page | hero-C, custom part, problem, why others fail, steps-B, quotes, inside, bonuses, fit, pricing, guarantee, FAQ, final CTA-A, footer |
| Checkout | checkout, footer |
