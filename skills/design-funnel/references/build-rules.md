# Build rules

## Both formats

- `CONTENT` object at the top. Every visible word comes from it, form labels and success text too.
- Mark the main button `data-cta="primary"`. In a multi-page file, mark each page `data-page="<name>"`.
- Set `<title>`, `lang`, and the viewport tag (HTML). Real `<button>`, `<a>`, `<label>`, one `<h1>` per page.
- Visible focus ring: `:focus-visible{outline:2px solid var(--accent);outline-offset:3px}`.

## React JSX

- One `.jsx` file, default export.
- Multi-page funnels: a `page` state switches views. No `<a href>` routing between pages.
- Tailwind utility classes (or the template's own CSS block when a template is used).
- Buttons use `onClick`, not `<form>` submit.
- At each page switch, add a 1-line comment on the visitor's mindset at that step (for example `// Bridge: they just opted in, interest is highest`).

## Standalone HTML

- One `.html` file. Pages are sections toggled with the `hidden` attribute.
- `CONTENT` as a JS object at the top of the script; render text from it with `textContent`.
- **Will be deployed or shared:** plain CSS in one `<style>` block, using the same values as the block classes. No Tailwind script: Play CDN is for development only.
- **Quick mockup:** Tailwind Play CDN is fine.
- Prototype step nav (to jump between pages) is allowed in a mockup only. Flag it in the handoff to remove.

## Mobile (375px)

- Type sizes come from `design-rules.md`.
- CTAs `w-full md:w-auto`. Layouts `flex-col md:flex-row`. No 2 columns at 375px.
- The button is visible on the first screen without scrolling.
- Touch targets at least 44px tall. Input text at least 16px, or phones zoom in.
- Full-height sections use `min-height:100svh`, not `100vh`.

## Marks

| Mark | Meaning | What to do |
|---|---|---|
| `// MOCK` | Text you made up to fit | On the line, or on a block's opening line to cover all of it |
| `[NEED: ...]` | Fact missing, from `copy-asset` | Never show it. Turn it into the matching placeholder, or leave the part out. List it in the handoff |
| `[CHECKOUT_LINK]`, `[CALENDAR_EMBED_URL]`, `[VIDEO_URL]` | Link or embed to add | Keep |
| `{IMAGE: what it shows}` | Image to add | Sized quiet box |
| `[TESTIMONIAL_1]`, `[PRICE]`, `[START_DATE]` | Proof, number, name, price, date to add | Keep. Never invent one |
