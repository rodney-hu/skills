# Section library

Tested parts to build pages from. They set spacing, slots, and behavior. The page's shape comes from `../layouts.md`, so move and resize parts to fit it. Do not stack them all centered.

## Use

1. Take the parts for the page from the recipe below, in order. A part with no copy: see "Gaps in the copy" in `../page-schemas.md`. Given copy keeps its own order, and the layout can change a part's shape.
2. Convert: JSX uses `className` and `{CONTENT.x.y}` for each `{{x.y}}`. HTML keeps `class` and renders `{{x.y}}` from `CONTENT`. A real or deployed HTML page uses plain CSS with the same values (`../build-rules.md`).
3. Each file lists its `CONTENT` slots. Use only those names. Add a slot only for given copy that fits none of them. `../page-schemas.md` maps other names onto them.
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

"Hero" means the block that `../layouts.md` ("First screen") names for your layout, with the email form or the button as written here. The custom part (`../layouts.md`) goes on the funnel's main page only, right after its first part or inside it, unless the recipe names another place. A page that is not the main page skips it. Limits are in `../design-rules.md`. For a course, modules go in steps-B. Use inside only for things that are not modules.

| Page | Parts, in order |
|---|---|
| Opt-in | hero with form, custom part, final CTA-B, footer |
| Waitlist | hero with form, custom part, final CTA-B with what early people get in `finalCta.subhead`, footer |
| Thank-you | thank-you steps, footer |
| Bridge / VSL | video, custom part, quotes, final CTA-A, footer |
| Calendar | calendar, footer |
| Confirmed | confirmed, footer |
| Webinar registration | hero with form, steps-A (three things they learn, with the custom part inside), author, final CTA-B, footer |
| Replay | video, final CTA-A, footer |
| Episode | episodes, final CTA-A, footer |
| Quiz or audit | quiz (the custom part is its result card), email form (capture-A), footer |
| Result | result (in `media.md`), footer |
| Application | hero with button, custom part, fit, application form, footer |
| Demo request | hero with button, custom part, quotes, application form, footer |
| Challenge page | hero with form, steps-A with the custom part inside, quotes, author, final CTA-B, footer |
| Offer page | hero with button, custom part, inside, quotes, FAQ, pricing, footer |
| Sales page | hero with button, custom part, problem, why others fail, steps-B, quotes, inside, bonuses, fit, pricing, guarantee, FAQ, final CTA-A, footer |
| Checkout | checkout, footer |
