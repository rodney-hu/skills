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
| Offer page | 350 | 6 |
| Sales page | 1,200 | 13 |

Example text inside the custom part (a sample email, a receipt) has its own limit: 60 words. The footer, error text, and thank-you view do not count toward the page.

- Say a thing once. If a line repeats the headline, cut it.
- Delete a section before you shrink its text.
- Given copy over a limit goes to `copy-edit` to cut (SKILL.md, Step 3).

## Space

- One idea per screen. A visitor should see one headline and one thing to look at.
- Sections: `py-24 md:py-40 px-6`. Heading to content: `mb-10 md:mb-16`. Between items: `gap-8` or more.
- Use only Tailwind steps 2, 4, 6, 8, 10, 12, 16, 24, 32, 40.
- Widths: wide `max-w-6xl`, text `max-w-xl`, form `max-w-md`.
- Separate with space first, a hairline second, a box last. At most one boxed element per section.

## Type

- H1 `text-4xl md:text-6xl leading-[1.05] tracking-tight`. A layout may go bigger from `md:` up. H2 `text-3xl md:text-5xl leading-[1.1]`. H3 `text-lg md:text-xl`. Body `text-base md:text-lg leading-relaxed`. Smallest text is 14px.
- Two fonts at most. Two weights at most, plus one for buttons.
- `text-wrap: balance` on headlines. No headline ends on a single word.
- Left-align anything longer than 2 lines.

## Color

- One accent. It goes on the main button and in the custom part. Nowhere else.
- One background for the whole page. Change it once at most, where the story turns. No light and dark stripes.
- Text on every background, and button text on the accent: 4.5:1 or more.

## Parts

- Main button: `bg-[var(--accent)] text-[var(--accent-fg)] rounded-[var(--radius)] px-8 py-4`. One style and one label per page.
- CTA: visible on the first screen and at the end. Longer pages add one after proof and one after the price.
- Form fields have a visible label above them. Ask only for what the next step needs.
- Logo: check its contrast against the header. A dark see-through logo needs a light surface.
- Images: sized box, `alt` text, `{IMAGE: what it shows}` until a real one exists. A hero photo keeps its subject clear: nothing on top of it.
- Real proof only. No proof given: use `[PLACEHOLDER]` in a working draft. In a page that will be shown to people, leave the section out and list it in the handoff.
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

Word limits kept · one idea per screen · section count kept · one background, one accent · one button style, one CTA target · layout and custom part named, not a repeat · none of the generic signs · labels on every field · contrast 4.5:1 · logo contrast checked · hero subject clear · movement works, and "reduce motion" shows everything at once · no sideways scroll at 375px · `scripts/check_funnel.py` passes.
