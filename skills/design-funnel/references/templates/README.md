# Funnel templates

Drop your funnel templates here. The skill uses one when you name it or ask for a quick start.

## What to drop

- `.jsx` or `.html`: a working page or funnel. Best option.
- `.png` / `.jpg`: a screenshot of a layout you like. The skill rebuilds the layout.
- `.md`: a written layout (sections in order, notes).

## Name and header

Name files by type: `booking-vsl.jsx`, `optin-thankyou.html`, `sales-longform.png`.

For code templates, add a short header comment so the skill can match it:

```
// Template: booking-vsl
// Type: Sales (Booking)
// Pages: bridge, calendar, confirmed
// Style: light, serif headlines. Restyle via :root variables.
```

## How the skill uses a template

1. Matches on type and pages from the header (or file name).
2. Keeps the layout, section order, components, sizes, and spacing.
3. Restyles it with the style input (`../style-tokens.md`).
4. Puts every word in one `CONTENT` object: given copy first, then `// MOCK`, then `[PLACEHOLDERS]`. Ready-made template words keep their mark until the user gives or approves them. On a real page with no proof, the quote section goes.
5. Builds a new custom part where the template's `CUSTOM PART` comment is, so two builds never match (`../layouts.md`).
6. Says which template it used in the handoff.

If the user names a template, use it even if the type differs, and adapt the pages.

## Included

| File | Type |
|---|---|
| `challenge-landing.jsx` | Challenge page (free challenge, sprint, bootcamp, workshop) |
