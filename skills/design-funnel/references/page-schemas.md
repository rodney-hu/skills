# Page schemas

Pick the funnel type, then build these pages. Every visible word goes in one `CONTENT` object at the top of the file.

## Pick the type

Use the goal first, then price and traffic. The user names a type: use it. The price bands are house rules, not research.

| Goal | Situation | Type |
|---|---|---|
| Collect emails | One useful free thing | Opt-in |
| | Visitors need different answers | Quiz or audit |
| | The result needs daily practice | Challenge |
| | The topic needs a live teacher | Webinar |
| | Nothing to give or sell yet | Waitlist |
| Sell | Under $100, warm traffic | Offer page, Checkout, Confirmed |
| | Under $100, cold traffic | Opt-in first, then sell by email |
| | $100 to $1,000, warm traffic | Long-form sales |
| | $100 to $1,000, cold traffic | Webinar or Mini-training, then the sales page |
| | Over $1,000 | Booking, with a bridge page first |
| | Over $1,000, and many poor-fit leads | Application |
| Book calls | Service or expert | Booking |
| | Software, or a team that buys | Demo request |
| Educate | One idea to explain | VSL bridge |
| | A skill to teach | Mini-training |

Price not known: a service is Booking, software is Demo request. Say what you assumed.

Software people can try alone (the user says there is a trial or self-serve sign-up): use the Offer page, and let the button open the trial.

Goal not stated: read it from the button.

| Button says | Goal |
|---|---|
| Download, Get, Join, Register, Send me | Collect emails |
| Buy, Enroll, Get access | Sell |
| Book, Schedule, Apply, See a demo | Book calls |
| Watch, Learn | Educate |

Write the pick in one line: `Type: <name>, because <goal>, <price>, <traffic>.` Something is unknown: say what you assumed.

Warn, recommend, never block: an offer over $1,000 with no teaching step (suggest a bridge or mini-training), a free offer inside a sales funnel (suggest a leads type), a user-picked type that clashes with this table (say why in one line, then build theirs).

## Funnel types and pages

The user asks for one page by name: build that page, plus its thank-you view if it has a form. A thank-you view is its own `data-page` view in the same file, never just a line under the form. List the pages you left out.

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
| Sales | Demo request | Demo request, Calendar, Confirmed |
| Sales | Offer page | Offer page, Checkout, Confirmed |
| Sales | Long-form, course launch | Sales page, Checkout, Confirmed |

Each page name matches a recipe in `sections/README.md`. Framing (challenge, course, sprint, bootcamp, workshop) only changes the words. It comes from the copy. When the user names no page type, a free one is a Challenge and a paid one is an Offer page. The user says "challenge page" and no price: build the Challenge page and write `[PRICE]` where the price goes.

## Slots

Slot names live in the `sections/` files. `brand` and `footer` are always there. `hero` is there when the recipe starts with a hero. Other pages take their H1 from their first part (`video.headline`, `thankYou.headline`, `calendar.headline`).

```js
const CONTENT = {
  brand:  { name: '' },
  hero:   { headline: '', subhead: '' },   // add cta when the hero has no form
  footer: { copyright: '', links: [] },
};
```

Then add only the slots the chosen parts list. The custom part gets its own group, `custom: { ... }`.

## Mapping given copy

| Given copy | Slot |
|---|---|
| Headline, Subheadline | `hero.headline`, `hero.subhead`. On a Bridge: `video.headline`, `video.subhead` |
| Bullets | `hero.bullets[]`. They push the button off the first phone screen: show them beside the custom part |
| Button | `capture.button` when the page has a form, else `hero.cta`. A button at the end repeats it from the same slot, or `finalCta.button` with the same words |
| About the offer | `finalCta.subhead` |
| About a person | `author.bio` |
| Trust line | `capture.microcopy`, or `proof.quotes[0]` if it is a quote |
| Problem, Cost of staying put | `problem.*` |
| Why other fixes fail | `others.*` |
| The method | `steps.*` |
| Proof | `proof.*` |
| What's inside, Bonuses | `inside.*`, `bonuses.*` |
| Who it is for / not for | `fit.*` |
| Price + value anchor | `pricing.*` |
| Guarantee, FAQ, Final CTA + PS | `guarantee.*`, `faq.*`, `finalCta.*` |
| Bridge: confirm, pattern break, offer summary | `video.subhead`, `finalCta.subhead`, `finalCta.headline` |
| Thank-you steps | `thankYou.*` |

- **gtm-campaign-brief JSON:** `goal.type` picks the category, `assets` rows where `skill` is `design-funnel` list the pages, `concept.hero_asset` is the main page, `offer.name` / `offer.price` fill offer slots, `message.cta` fills every CTA. The brief is a plan, not page copy: anything it does not spell out is mock or placeholder.
- Given copy in another order than the recipe: the copy's order wins.
- A part the copy does not cover: mock it (marked `// MOCK`), leave a placeholder, or drop it. List what you dropped.
- Copy with no matching slot: add a slot. Never drop given copy silently.
