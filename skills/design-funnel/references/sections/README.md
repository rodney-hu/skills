# Section library

Tested parts to build pages from. They set spacing, slots, and behavior. The page's shape comes from `../layouts.md`, so move and resize parts to fit it. Do not stack them all centered.

## Use

1. Follow the page recipe below in order (given copy's order wins; reshape blocks to fit `../layouts.md`).
2. Convert blocks to JSX (`className`, `{CONTENT.x.y}`) or HTML (`class`, `textContent`, plain CSS on real pages per `../build-rules.md`).
3. Use each file's exact `CONTENT` slot names; add a slot only for given copy that fits none.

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

"Hero" means the block that `../layouts.md` ("First screen") names for your layout, with the email form or the button as written here. The custom part (`../layouts.md`) goes on the funnel's main page only, right after its first part or inside it, unless the recipe names another place ("custom part inside" means inside that block's same `<section>`, above or beside the list, so it does not add an extra section). A page that is not the main page skips it. Limits are in `../design-rules.md`. For a course, modules go in steps-B. Use inside only for things that are not modules.

| Page | Parts, in order | Page rules |
|---|---|---|
| Opt-in | hero with form, custom part, final CTA-B, footer | Email only. Say what arrives and when. No menu, second offer, or "Subscribe" button |
| Waitlist | hero with form, custom part, final CTA-B (`finalCta.subhead` = early perk), footer | Say what is coming and what early people get. No fake queue numbers or dates |
| Thank-you | thank-you steps, footer | One action (2–3 short steps); first step says when email arrives. No pitch before the promise is kept |
| Bridge / VSL | video, custom part, quotes, final CTA-A, footer | Video on first screen, no autoplay. Show length (~30s offer, ~60s explainer, or full VSL length) |
| Calendar | calendar, footer | Call length, topic, and who they meet beside the calendar. Don't repeat the full pitch |
| Confirmed | confirmed, footer | Repeat what they booked or bought and the next step |
| Webinar registration | hero with form, steps-A (3 takeaways, custom part inside), author, final CTA-B, footer | Date, time, time zone near headline. Say if a replay comes. Never label a recording "live" |
| Replay | video, final CTA-A, footer | Video first, no autoplay. Show length and takeaway, then one next step |
| Episode | episodes, final CTA-A, footer | Video first, no autoplay. Show length and takeaway. Don't lock episodes without a reason |
| Quiz or audit | quiz (custom part = result card), email form (capture-A), footer | One question per screen. Say what the result gives before asking for email. No invented score |
| Result | result (in `media.md`), footer | Name their answer, one useful next step, one button. Never hide behind a second form |
| Application | hero with button, custom part, fit, application form, footer | One question per screen or one short column. Say who it is for and what happens after. Ask only what you use |
| Demo request | hero with button, custom part, quotes, application form, footer | Show the calendar right after the form, never "We will be in touch" |
| Challenge page | hero with form, steps-A (custom part inside), quotes, author, final CTA-B, footer | Show daily effort, end result, and start day. Title and one line per day |
| Offer page | hero with button, custom part, inside, quotes, FAQ, pricing, footer | Show price (or real starting price); answer main doubts near it. No fake crossed-out prices or stock counts |
| Sales page | hero with button, custom part, problem, why others fail, steps-B, quotes, inside, bonuses, fit, pricing, guarantee, FAQ, final CTA-A, footer | Same price and honesty rules as Offer page |
| Checkout | checkout, footer | Show full cost up front. No late fees or forced account sign-up |

**Every page:** Match the headline to the ad, email, or post that sent the visitor. Cut unnecessary form fields; keep forms one column. Never use fake timers; real deadlines show a real date.

**By traffic:** Cold traffic gets one small free step (a free call counts) and sees the problem before the price. Warm traffic gets a shorter path to the offer. Hot traffic keeps the same pages with price or call length in the first subhead.
