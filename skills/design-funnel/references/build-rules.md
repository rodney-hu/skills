# Build rules

## Both formats

- Mark main buttons `data-cta="primary"`. In multi-page files, wrap each view in `<main data-page="<literal-name>">` (never `<section>`; the checker counts sections and reads literal `data-page` names).
- Use semantic `<button>`, `<a>`, `<label>`, and one `<h1>` per page. A button that switches views in the same file is a `<button>`; keep `<a>` only for external links or same-page anchors.
- Multi-view real pages: support `#<data-page>` hash URLs (`#confirmed`, `#replay`, `#episode-2`) and list them in the handoff for hosted checkout, calendar, and email return links.
- Visible focus ring: `:focus-visible{outline:2px solid var(--accent);outline-offset:3px}` (if accent is under 3:1 on background, use `var(--text)`).

## React JSX

- One `.jsx` file with default export. Switch multi-page views with `page` state (no `<a href>` view routing).
- Use Tailwind utilities (or the template's CSS block when using a template).
- Use button `onClick`, not `<form>` submit (blocks' `<form>` becomes `<div>`).
- Add a 1-line comment at each view switch noting the visitor's mindset (e.g. `// Bridge: they just opted in, interest is highest`).

## Standalone HTML

- One `.html` file with `<title>`, `lang`, and viewport meta. Toggle views with `hidden` on `<main>`. Render `CONTENT` with `textContent`.
- **Real / deployed page:** plain CSS in one `<style>` block matching the block values. No Tailwind Play CDN.
- **Mockup only:** Tailwind Play CDN and prototype step-nav / skip links are allowed (flag in handoff to remove).

## Mobile (375px)

- CTAs `w-full md:w-auto` (stay full width in narrow columns like price or checkout). Stack layouts `flex-col md:flex-row` (or `lg:flex-row` if tight at 768px); no 2 columns at 375px.
- Touch targets at least 44px tall (`py-3` on text links). Input text at least `16px` to prevent phone zoom.
- Full-height sections use `min-height:100svh`, not `100vh`.

## Marks (single source of truth)

| Mark | Meaning | Rule |
|---|---|---|
| `// MOCK` | Made-up copy or custom-part example data (must show "Example" next to it) | Place on the line or block opening line; blocked by `--final` until approved |
| `// MOCK ok` | Approved mock text (user or brief-approved example data) and small working labels (field labels, errors, "Example", link names, alt text) | Accepted by `--final`; list approved text in handoff (one shared line for small labels) |
| `[NEED: ...]` | Missing fact from `copy-asset` | Never ship; convert to placeholder or drop, and list in handoff |
| `[FORM_ENDPOINT]`, `[CALENDAR_EMBED_URL]`, `[VIDEO_URL]`, `[..._LINK]` | Missing link or embed (change `copy-asset`'s `[CHECKOUT LINK]` space to `_`) | Keep until given; `--final` lists them |
| `{IMAGE: what it shows}` | Missing image | Render in a sized quiet box |
| `[TESTIMONIAL_1]`, `[PRICE]`, `[START_DATE]`, `[SEND_TIME]` | Missing proof, number, name, price, or date | Never invent; keep facts as placeholders; for proof, keep in mockup or drop on real page |
