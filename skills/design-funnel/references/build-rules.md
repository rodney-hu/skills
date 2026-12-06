# Build rules

## React JSX

- One `.jsx` file, default export, `CONTENT` object at the top.
- Multi-page funnels: a `page` state switches views. No `<a href>` routing.
- Tailwind utility classes (or the template's own CSS block when a template is used).
- Buttons use `onClick`, not `<form>` submit.
- At each page switch, add a 1-line comment on the visitor's mindset at that step (for example `// Bridge: they just opted in, interest is highest`).
- Prototype step nav (to jump between pages) is allowed. Flag it in the handoff to remove.

## Standalone HTML

- One `.html` file, Tailwind Play CDN.
- `CONTENT` as a JS object at the top of the script; render text from it.
- Pages are sections toggled with `display: none`.

## Mobile (375px safe)

- H1 `text-3xl` on mobile, scale up at `md:`. Body `text-base`.
- CTAs `w-full md:w-auto`. Layouts `flex-col md:flex-row`.
- Button visible without scrolling on the first screen where possible.
- Touch targets at least 44px tall.

## Placeholders

- Links and embeds: `[CHECKOUT_LINK]`, `[CALENDAR_EMBED_URL]`, `[VIDEO_URL]`.
- Images: `{IMAGE: what it shows}` in a sized gray box.
- Proof, numbers, names, prices, dates: `[TESTIMONIAL_1]`, `[PRICE]`, `[START_DATE]`.
