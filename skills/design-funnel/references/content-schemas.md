# Funnel CONTENT Object Schemas

All copy lives in one `CONTENT` block at the top of the output file — never hardcode strings in JSX or HTML.

## Universal Slots

```js
const CONTENT = {
  brand: {
    name: '',          // Brand name from research
    tagline: '',       // One-line positioning
    accentColor: '',   // Hex from brand (fallback: '#6366f1')
  },
  meta: {
    audience: '',      // ICP label — "For [who]"
    hook: '',          // H1 — Promise + Pivot + Exclusion formula
    subhead: '',       // Supporting sentence using their language
    cta: '',           // Primary button text
    reassurance: '',   // Below-CTA trust line
  },
  proof: [],           // [{ type: 'stat'|'quote'|'logo', value, label? }]
  footer: {
    copyright: '',
    links: ['Terms', 'Privacy', 'Contact'],
  }
}
```

## Category Extensions

- **LEADS — Opt-in:** `leadMagnet: { title, tagline, pills: [] }`, `thankYou: { headline, steps: [] }`
- **LEADS — Challenge:** `challenge: { name, duration, dailyTopics: [], startDate, registrationCta, upsellHeadline }`
- **EDUCATIONAL — VSL Bridge:** `bridge: { alertBanner, vslTitle, vslRuntime, nextStepCta, caseStudies: [] }`
- **EDUCATIONAL — Mini-Training:** `training: { seriesTitle, episodes: [{ title, duration, takeaway }], pitchCta }`
- **SALES — Booking:** `bridge: { alertBanner, vslTitle, vslRuntime, bookingCta, caseStudies: [] }`, `calendar: { headline, subhead, calendarEmbed: '[CALENDAR_EMBED_URL]' }`
- **SALES — Long-form:** `sales: { problemStatement, mechanism, benefits: [], price, priceAnchor, guarantee, faq: [], checkoutCta }`
- **SALES — Course Launch:** `course: { name, modules: [], bonuses: [], price, priceAnchor, closingDate, salesCta }`
