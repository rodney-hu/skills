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
| | $100 to $1,000, cold traffic | Mini-training that ends in the sales page. The topic needs a live teacher: Webinar, with the sales page as a second file |
| | Over $1,000 | Booking, with a bridge page first |
| | Over $1,000, and many poor-fit leads | Application |
| Book calls | Service or expert | Booking |
| | Software, or a team that buys | Demo request |
| | Many poor-fit leads, or the button says Apply | Application |
| Educate | One idea to explain | VSL bridge |
| | A skill to teach | Mini-training |

Price not known: a service is Booking, software is Demo request. Say what you assumed.

Software people can try alone (the user says there is a trial or self-serve sign-up): use the Offer page alone, with no Checkout or Confirmed, and let the button open the trial.

Goal not stated: read it from the button.

| Button says | Goal |
|---|---|
| Download, Get, Join, Register, Send me | Collect emails |
| Buy, Enroll, Get access | Sell |
| Book, Schedule, Apply, See a demo | Book calls |
| Watch, Learn | Educate |

Write the pick in one line: `Type: <name>, because <goal>, <price>, <traffic>.` Something is unknown: say what you assumed.

Warn, recommend, never block: a sales or offer page the user picked for an offer over $1,000 (suggest Booking), a free offer inside a sales funnel (suggest a leads type), a user-picked type that clashes with this table (say why in one line, then build theirs).

## Funnel types and pages

The user asks for one page by name: build that page. It has a form: also build the page that comes next in its row (thank-you, result, or calendar), as its own `data-page` view in the same file, never just a line under the form. List the pages you left out.

**Main page:** the first page in the row, or the only page the user asked for. It gets the layout and the custom part. A brief that names another main page wins. The checker's `--type` is always the first page in the file.

| Category | Type | Pages, in order |
|---|---|---|
| Leads | Opt-in | Opt-in, Thank-you |
| Leads | Challenge | Challenge page, Thank-you |
| Leads | Webinar | Webinar registration, Thank-you, Replay |
| Leads | Waitlist | Waitlist, Thank-you |
| Leads | Quiz or audit | Quiz, Result |
| Educational | VSL bridge | Opt-in, Bridge |
| Educational | Mini-training | Opt-in, Episode 1 to 3, then the Sales page and what follows it below. Over $1,000 or price not known: Calendar, Confirmed |
| Sales | Booking | Bridge, Calendar, Confirmed |
| Sales | Application | Application, Calendar, Confirmed |
| Sales | Demo request | Demo request, Calendar, Confirmed |
| Sales | Offer page | Offer page, Checkout, Confirmed |
| Sales | Long-form, course launch | Sales page, Checkout, Confirmed |

Each page name matches a recipe in `sections/README.md`. Framing (challenge, sprint, bootcamp, workshop) only changes the words. No page type named: free uses Challenge; paid follows the price rows above. "Challenge page" with no price puts `[PRICE]` in `capture.microcopy`.

## Slots

Slot names live in `sections/*.md`. Always include `brand` and `footer`, plus `hero` when the recipe starts with a hero (other pages take their H1 from their first part: `video.headline`, `thankYou.headline`, `calendar.headline`, or the active quiz question). Add only the slots your chosen blocks list, plus `custom: { ... }` for the custom part.

```js
const CONTENT = {
  brand:  { name: '' },
  hero:   { headline: '', subhead: '' },   // add cta when the hero has no form
  footer: { copyright: '', links: [] },
};
```

`CONTENT` holds visible words plus standard non-visible metadata keys ignored by the checker (`href`, `placeholder`, `error`, `alt`, `embed`, `image`, `type`, `kind`, `id`, `key`, `slug`); keep other JS logic out of `CONTENT`.

### Multi-page files

The first page and small views (`thankYou`, `calendar`, `confirmed`, `checkout`, `result`) live at the top level of `CONTENT`. Any additional full page gets its own group under `pages: { <type>: { ... } }` matching its `data-page` attribute (`optin`, `bridge`, `replay`, `episode`, `sales`), so `check_funnel.py` checks each page against its own limits.

## Mapping given copy

Standard sections map straight to their block slots (`problem`, `others`, `steps`, `proof`, `inside`, `bonuses`, `fit`, `pricing`, `guarantee`, `faq`, `finalCta`, `thankYou`). Non-obvious mappings:

| Given copy | Slot |
|---|---|
| Headline, Subheadline | `hero.headline`, `hero.subhead` (Bridge: `video.headline`, `video.subhead`; put any confirm line before the subhead) |
| Bullets | `hero.bullets[]` (if they push the button off the first phone screen, move them beside the custom part) |
| Button | `capture.button` (hero with form), `video.cta` (Bridge), or `hero.cta` (repeat the same label in `application.button` / `finalCta.button`; if copy has multiple labels for one step, use the first everywhere and list the rest unless "word for word") |
| Price (when given) | `pricing.*` on priced pages; `finalCta.subhead` on Bridge; `hero.reassurance` on Application and Demo request |
| About offer / person | `finalCta.body` (or `finalCta.subhead` when 20 words or less) / `author.bio` |
| Trust line | `capture.microcopy` (hero with form), `video.reassurance` (Bridge), else `hero.reassurance` (quotes go in `proof.quotes[0]`) |
| Bridge break / summary / decline | `finalCta.headline`, `finalCta.subhead`, `finalCta.decline` |

- **`gtm-campaign-brief` JSON:** `goal.type` picks category, `assets` rows where `skill` is `design-funnel` list pages, `concept.hero_asset` is the main page, `offer.name` / `offer.price` fill offer slots, `message.cta` fills CTAs. Unspecified copy is mock or placeholder.
- **Order & gaps:** Given copy's section order wins over the recipe. Mock essential missing text (`// MOCK`), use `[PLACEHOLDER]` for missing facts (see `build-rules.md`), and only include bonuses or guarantees when given. For other missing sections, mock on a mockup or drop on a real page (list drops in the handoff). Add a slot if given copy fits none; never drop given copy silently.
