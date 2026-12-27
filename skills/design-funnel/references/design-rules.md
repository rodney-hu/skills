# Design rules

The house look is calm: few words, one idea at a time, a lot of space, small smooth movement. Colors and fonts come from the style input. The page's shape comes from `layouts.md`. These rules decide everything else.

## Words

Hard limits. They are house rules, not research.

| Part | Most words |
|---|---|
| Headline (H1, H2) | 10 |
| Subhead | 20 |
| Bullet, step title | 10 |
| Step or card text | 20 |
| Section text (`body`, `bio`) | 40 |
| Button | 5 |
| FAQ answer, quote | 40 |

| Page | Most words in total | Most sections (footer not counted) |
|---|---|---|
| Opt-in, waitlist | 120 | 3 |
| Thank-you, confirmed, calendar, replay, checkout | 80 | 2 |
| Bridge, webinar, quiz, application, demo request, episode | 200 | 4 |
| Offer page, challenge | 350 | 6 |
| Sales page | 1,200 | 13 |

Example text inside the custom part (a sample email, a receipt) has its own limit: 60 words. The footer and error text do not count. Each small view (thank-you, checkout) is counted on its own.

- Say a thing once. If a line repeats the headline, cut it.
- Delete a section before you shrink its text.
- Given copy over a limit goes to `copy-edit` to cut (SKILL.md, Step 3).

## Space

- One idea per screen. A visitor should see one headline and one thing to look at.
- Nothing slides over words. A sticky or moving scene has its own space, and text stops before it.
- Sections: `py-24 md:py-40 px-6` is the normal size. First screens, one-screen pages, and the short parts in `sections/` may use less, as their block shows.
- Every section keeps its top and bottom space, also after a background change. Never set one to 0 to save room. A short part (guarantee, price, FAQ) gets the same space, so two headlines do not sit together.
- Heading to content: `mb-10 md:mb-16`. Between cards and steps: `gap-8` or more. Lines of one list or one form can sit closer (`4` or `6`).
- Use only Tailwind steps 2, 3, 4, 6, 8, 10, 12, 16, 24, 32, 40.
- Widths: wide `max-w-6xl`, headlines `max-w-2xl` to `4xl`, text `max-w-xl`, email form `max-w-md`, application form `max-w-xl`.
- A template keeps its own sizes, widths, and spacing.
- Separate with space first, a hairline second, a box last. At most one boxed element per section.

## Type

- H1 `text-4xl md:text-6xl leading-[1.05] tracking-tight`. A layout may go bigger from `md:` up. Small pages (calendar, checkout) may stay at `text-4xl`. A headline beside a video or in a half column may use `md:text-5xl`. Quotes and prices may be large, as their blocks show. H2 `text-3xl md:text-5xl leading-[1.1]`. H3 `text-lg md:text-xl`. Body `text-base md:text-lg leading-relaxed`. Smallest text is 14px.
- Two fonts at most. Two weights at most, plus one for buttons.
- `text-wrap: balance` on headlines. From 768px up, no headline ends on a single word.
- Left-align anything longer than 2 lines.

## Color

- One accent. It goes on the main button, the focus ring, and in the custom part. Nowhere else.
- One background for the whole page. Change it once at most, where the story turns. No light and dark stripes.
- Text on every background, and button text on the accent: 4.5:1 or more.

## Parts

- Main button: `bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4`. One style and one label per page. Each `data-page` view is a page, so a checkout can have its own words.
- CTA: visible on the first screen and at the end. A button that stays on the screen all the way down counts for both. Longer pages add one after proof and one after the price.
- Form fields have a visible label above them. Ask only for what the next step needs.
- Logo: check its contrast against the header. A dark see-through logo needs a light surface.
- Images: sized box, `alt` text, `{IMAGE: what it shows}` until a real one exists. A hero photo keeps its subject clear: nothing on top of it.
- Real proof only. No proof given: use `[PLACEHOLDER]` in a working draft. A mockup is a working draft. In a page that will be shown to people, leave the section out and list it in the handoff.
- Movement: `motion.md`.

## Signs of a generic page (never)

- A small caps label above every heading
- Three equal cards in a row as the default answer
- Everything centered, all the way down
- Icon in a tinted square, star or sparkle marks, emoji, pill badges
- Gradient text, glow, purple-to-blue backgrounds
- Numbers like 01, 02, 03 on things that are not in order
- Trust rows that say nothing ("Free. Simple. No fluff.")

## Check before handoff

Word limits kept · one idea per screen · section count kept · every section keeps its space · one background, one accent · one button style, one CTA target · layout and custom part named, not a repeat · none of the generic signs · labels on every field · contrast 4.5:1 · logo contrast checked · hero subject clear · scroll slowly at 375px and 1280px: no words covered at any point · movement works, and "reduce motion" shows everything at once · no sideways scroll at 375px · `scripts/check_funnel.py` passes.
