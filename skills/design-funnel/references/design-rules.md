# Design rules

The house look is calm: few words, one idea at a time, a lot of space, small smooth movement. Colors, fonts, and corners come from the style input. The page's shape comes from `layouts.md`. Sizes, space, and word limits come from here, also when a design system has its own. A template keeps its own sizes, widths, and space.

When an explicit `Style reference` (mold) is provided, its visual grammar overrides the default "calm" aesthetic bans below (single boxed element, card grids, glows/gradients, surface effects) and the space sizes here (spacing density). Word limits, 4.5:1 contrast, 375px mobile behavior, one CTA target per page, and real-proof rules never yield.

## Words

Hard limits. They are house rules, not research.

| Part | Most words |
|---|---|
| Headline (H1, H2), quiz question | 10 |
| Subhead | 20 |
| Bullet, step title, card title, answer option | 10 |
| Step or card text, thank-you step, small text under a form or button | 20 |
| Section text (`body`, `bio`) | 40 |
| Button | 5 |
| FAQ answer, quote | 40 |

| Page | Most words in total | Most sections (footer not counted) |
|---|---|---|
| Opt-in, waitlist | 120 | 3 |
| Thank-you, confirmed, calendar, replay, checkout, quiz result | 80 | 2 |
| Bridge, webinar, quiz, application, demo request, episode | 200 | 4 |
| Offer page, challenge | 350 | 6 |
| Sales page | 1,200 | 13 |

Example text inside the custom part (a sample email, a receipt) has its own limit: 60 words. The footer and error text do not count. Each page in a file is counted on its own, against its own row. A quiz result counts for each result.

- Your own mock text: say a thing once, and delete a section before you shrink its text.
- Given copy over a word or section limit: `copy-edit` cuts it (SKILL.md, Step 3). Never cut it yourself. "Word for word": nothing is cut, and the limits only warn.

## Space

Whitespace creates the calm, premium feel. Let `sections/*.md` own block-level padding and margins; follow these rules across every page:

- One idea per screen: one headline and one thing to look at.
- Nothing slides over words. A sticky or moving scene keeps its own space; text stops before it.
- Generous section breathing room (`py-24 md:py-40 px-6` default; shorter only where a block in `sections/` sets less). Never set top or bottom padding to 0 to save room, even after a background change.
- Keep reading widths narrow (`max-w-xl` for prose, `max-w-md` for email/price/checkout, `max-w-6xl` wide).
- Separate with space first, a hairline second, a box last. At most one boxed element per section.

## Type

- Baseline sizes: H1 `text-4xl md:text-6xl leading-[1.05] tracking-tight`, H2 `text-3xl md:text-5xl leading-[1.1]`, H3 `text-lg md:text-xl`, Body `text-base md:text-lg leading-relaxed` (set once on `<body>`). Blocks in `sections/` may adjust H1 size where noted. Smallest text is `14px`.
- Two fonts at most. Two weights at most, plus one for buttons.
- `text-wrap: balance` on headlines; from 768px up, no headline ends on a single word.
- Left-align anything longer than 2 lines.

## Color

- One accent: main button, focus ring, and custom part only. If the style gives two accents, use the main button's accent.
- One background for the page. Shift it once at most where the story turns (no light/dark stripes; a scroll color shift counts as that one change).
- 4.5:1 contrast or higher for all text and button text.
- Do not dim readable text or placeholders with `opacity` (set `::placeholder { color: var(--muted); opacity: 1; }`); use `--muted` or strikethrough instead.

## Parts

- **Main button:** `bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4`. One style and one label per `data-page` view (including nav and form buttons; "word for word" keeps given labels).
- **CTA placement:** Visible on the first screen and at the end. Skip the first-screen button only when the screen itself is the action (quiz, One question, thank-you, confirmed, calendar); a sticky button counts for both. Sales pages repeat the CTA after proof (or steps if no proof) and after price.
- **Forms:** Visible label above every field. Ask only for what the next step needs.
- **Logo & images:** Check logo contrast against the header. Give images a sized box, `alt` text, and `{IMAGE: what it shows}` until real art exists. Keep hero subjects clear of overlapping text.
- **Proof & motion:** Real proof only (mockup uses `[PLACEHOLDER]`; real page drops empty proof and notes it). Movement follows `motion.md`.

## Signs of a generic page (never)

- A small caps label above every heading
- Three equal cards in a row as the default answer
- Everything centered, all the way down
- Icon in a tinted square, star or sparkle marks, emoji, pill badges
- Gradient text, glow, purple-to-blue backgrounds
- Numbers like 01, 02, 03 on things that are not in order
- Trust rows that say nothing ("Free. Simple. No fluff.")

## Visual check (browser, 375px and 1280px)

Run `scripts/check_funnel.py` first, then verify what the script cannot see: one idea per screen · generous section space · one background and one accent · distinct layout and custom part · no generic signs · logo contrast and clear hero subject · scroll slowly at both widths with no covered words or sideways scroll · motion works and reduced motion shows everything at once.
