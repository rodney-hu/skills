# Page schemas

Pick the funnel type, then build these pages. Every visible word goes in one `CONTENT` object at the top of the file.

## Funnel types and pages

| Category | Type | Pages, in order |
|---|---|---|
| Leads | Opt-in | Opt-in, Thank-you |
| Leads | Challenge | Registration, Thank-you (+ optional upsell) |
| Leads | Webinar | Registration, Thank-you, Replay |
| Educational | VSL bridge | Opt-in, Bridge (video + case studies), Next step |
| Educational | Mini-training | Opt-in, Episodes 1 to 3, Pitch |
| Sales | Booking | Bridge (video + case studies), Calendar, Confirmed |
| Sales | Long-form | Sales page, Checkout stub, Thank-you |
| Sales | Course launch | Sales page, Checkout stub, Thank-you |
| Offer page | Challenge, course, sprint, bootcamp, workshop | One page: hero + opt-in, what's inside, proof, author, second CTA, success state |

Framing (challenge, course, sprint, bootcamp, workshop) only changes the words, so it comes from the copy. The layout stays the same.

## Universal slots

```js
const CONTENT = {
  brand:  { name: '', logo: '' },
  meta:   { audience: '', headline: '', subhead: '', cta: '', reassurance: '' },
  proof:  [],   // [{ type: 'stat'|'quote'|'logo', value, label }] — placeholders only unless given
  footer: { copyright: '', links: ['Terms', 'Privacy', 'Contact'] },
};
```

## Type extensions

- **Opt-in:** `leadMagnet: { title, tagline, bullets: [] }`, `thankYou: { headline, steps: [] }`
- **Challenge:** `challenge: { name, duration, days: [{ title, teaser }], startDate, cta, upsellHeadline }`
- **Webinar:** `webinar: { title, date, host, bullets: [], replayEmbed: '[REPLAY_URL]' }`
- **VSL bridge:** `bridge: { alertBanner, videoTitle, videoRuntime, videoEmbed: '[VIDEO_URL]', nextStepCta, caseStudies: [] }`
- **Mini-training:** `training: { seriesTitle, episodes: [{ title, duration, takeaway }], pitchCta }`
- **Booking:** `bridge` as above with `bookingCta`, plus `calendar: { headline, subhead, embed: '[CALENDAR_EMBED_URL]' }`
- **Long-form:** `sales: { problem, mechanism, benefits: [], inside: [], bonuses: [], price, priceAnchor, guarantee, faq: [], checkoutCta }`
- **Course launch:** `course: { name, modules: [], bonuses: [], price, priceAnchor, closingDate, salesCta }`
- **Offer page:** see `templates/challenge-landing.jsx` for the full slot set.

## Mapping given copy

- **copy-funnel pages:** each section header maps to the slot of the same job (Headline to `meta.headline`, Button to `meta.cta`, sales page blocks to `sales.*`).
- **gtm-campaign-brief JSON:** `goal.type` picks the category, `assets` rows where `skill` is `design-funnel` list the pages, `concept.hero_asset` is the main page, `offer.name` / `offer.price` fill offer slots, `message.cta` fills every CTA. The brief is a plan, not page copy: anything it does not spell out is mock or placeholder.
- A section the copy does not cover: mock it (marked `// MOCK`) or leave a placeholder. Never drop a section silently; list it in the handoff.
