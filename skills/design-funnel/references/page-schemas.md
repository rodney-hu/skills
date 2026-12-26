# Page schemas

Pick the funnel type, then build these pages. Every visible word goes in one `CONTENT` object at the top of the file.

## Funnel types and pages

| Category | Type | Pages, in order |
|---|---|---|
| Leads | Opt-in | Opt-in, Thank-you |
| Leads | Challenge | Challenge page, Thank-you |
| Leads | Webinar | Webinar registration, Thank-you, Replay |
| Leads | Waitlist | Waitlist, Thank-you |
| Leads | Quiz or audit | Quiz, Result |
| Educational | VSL bridge | Opt-in, Bridge |
| Educational | Mini-training | Opt-in, Episode 1 to 3, Sales page or Calendar |
| Sales | Booking | Bridge, Calendar, Confirmed |
| Sales | Application | Application, Calendar, Confirmed |
| Sales | Demo request | Demo request, Confirmed |
| Sales | Long-form, course launch | Sales page, Checkout, Confirmed |
| Offer page | Challenge, course, sprint, bootcamp, workshop | One offer page with a success state |

Each page name matches a recipe in `sections/README.md`. Framing (challenge, course, sprint, bootcamp, workshop) only changes the words. It comes from the copy.

## Slots

Slot names live in the `sections/` files. Always present:

```js
const CONTENT = {
  brand:  { name: '' },
  hero:   { headline: '', subhead: '', cta: '' },
  footer: { copyright: '', links: [] },
};
```

Then add only the slots the chosen parts list. The custom part gets its own group, `custom: { ... }`.

## Mapping given copy

| Given copy | Slot |
|---|---|
| Headline, Subheadline | `hero.headline`, `hero.subhead` |
| Bullets | `hero.bullets[]` |
| Button | `hero.cta`, `capture.button`, `finalCta.button` (same words) |
| Trust line | `capture.microcopy`, or `proof.quotes[0]` if it is a quote |
| Problem, Cost of staying put | `problem.*` |
| Why other fixes fail | `others.*` |
| The method | `steps.*` |
| Proof | `proof.*` |
| What's inside, Bonuses | `inside.*`, `bonuses.*` |
| Who it is for / not for | `fit.*` |
| Price + value anchor | `pricing.*` |
| Guarantee, FAQ, Final CTA + PS | `guarantee.*`, `faq.*`, `finalCta.*` |
| Bridge: confirm, pattern break, offer summary | `video.headline`, `finalCta.subhead`, `finalCta.headline` |
| Thank-you steps | `thankYou.*` |

- **gtm-campaign-brief JSON:** `goal.type` picks the category, `assets` rows where `skill` is `design-funnel` list the pages, `concept.hero_asset` is the main page, `offer.name` / `offer.price` fill offer slots, `message.cta` fills every CTA. The brief is a plan, not page copy: anything it does not spell out is mock or placeholder.
- A part the copy does not cover: mock it (marked `// MOCK`), leave a placeholder, or drop it. List what you dropped.
- Copy with no matching slot: add a slot. Never drop given copy silently.
