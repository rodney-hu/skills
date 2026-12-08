# Design rules

Taste rules every build follows, so pages look the same quality every time. Colors and fonts come from the style input; these rules decide everything else.

## Type
- H1 `text-4xl md:text-6xl font-bold tracking-tight leading-[1.05]`. H2 `text-2xl md:text-4xl font-bold`. H3 `text-lg md:text-xl font-semibold`. Body `text-base md:text-lg leading-relaxed`. Small `text-sm`.
- Two fonts max (heading, body). Weights: 400, 600, 700.
- Line length 45 to 75 characters: text blocks `max-w-2xl`. Left-align anything longer than 3 lines.
- No all-caps except eyebrow labels (`text-xs tracking-widest uppercase`).

## Space (8px grid)
- Use only Tailwind steps 2, 4, 6, 8, 12, 16, 24.
- Section `py-16 md:py-24 px-6`. Inside a section: heading to content `mb-8 md:mb-12`, between items `gap-6`.
- Widths: wide `max-w-5xl`, text `max-w-2xl`, form `max-w-md`. All `mx-auto`.

## Color
- 60% `--bg`, 30% `--surface`, 10% `--accent`. One accent only.
- Accent goes on the primary button, one key word in the H1, and small icons. Nowhere else.
- Body text 4.5:1 contrast on its background; button text 4.5:1 on accent.

## Rhythm
- Alternate `--bg` and `--surface` between sections. No two same-color sections in a row.
- One section, one idea. Opt-in page: hero, 3 bullets, proof. Max 7 sections on any page.
- Order: promise, proof, how it works, offer, risk reversal (guarantee, FAQ), final CTA.

## Components
- Primary button: `bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4 font-semibold`, hover `brightness-110`, `transition 150ms`. One style, one label per page.
- CTA placement: above the fold, after proof, after the offer, at the end.
- Card: `bg-[var(--surface)] border border-[var(--border)] rounded-[var(--radius)] p-6`. No shadow on dark themes; `shadow-sm` on light.
- Logo: inspect contrast against the header background; place dark-ink transparent logos on a light surface or light crest plate, never directly on a dark fill.
- Images: sized box (`aspect-video` or `aspect-square`) with `{IMAGE: what it shows}`. Avatars 48px round.
- Hero focal imagery: when a hero uses a focal background image, keep the subject unobstructed instead of covering it with a right-side summary card.
- Icons: one set, 20 to 24px, or a plain check mark. No emoji.
- Motion: hover and color transitions only.

## Never
- More than one accent color, gradient text, shadows on dark, centered paragraphs longer than 3 lines, 2+ columns at 375px, a form with more fields than the goal needs.

## Check before handoff
Type scale used · spacing from the 8px steps · one accent · sections alternate · one primary button style · CTA after proof · logo contrast checked against header · hero focal subject unobstructed · no horizontal scroll at 375px.
