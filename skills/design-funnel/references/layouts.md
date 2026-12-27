# Layouts

Pick one for the funnel's main page (`page-schemas.md` says which that is). Every page after it keeps its colors, type and alignment. Each has a different shape, so two funnels never look like the same page in new colors.

## Pick

| Layout | Shape | Good for |
|---|---|---|
| **Open field** | First screen is one big headline on the empty side of a full-width scene. Then one custom part. Then the form or button again | A feeling or a place: health, travel, hobbies |
| **Side stage** | Left half stays still with the promise and button. Right half scrolls. On mobile it stacks | Only when a visitor must read three or more things with the button in view. Not a default |
| **Object first** | The thing itself is large in the center. Few words sit around it. The H1 keeps its size | Products, books, tools, anything with a cover |
| **Letter** | One narrow column, left-aligned, reads like a note from a person. The form is part of the letter | Email courses, newsletters, solo experts |
| **Path** | A thin line runs down the page and links the steps, left and right of it | Challenges, multi-day courses, methods |
| **One question** | One question fills the screen. The answer opens the next one | Quiz, audit, application |

Side stage and "left text, right box" are what most pages look like. Before you pick one, name why Letter, Path, Object first, and Open field do not fit. For a service, try Object first (the finished work is the object) or Letter (a note from the expert).

Long sales pages: use one of these for the first two screens, then the sales recipe in `sections/README.md`.

## First screen

"Left headline, email box with the button beside it, empty right side" is not a finished first screen. The recipes say only "hero". This table says how to build it:

| Layout | Start from | Where the form or button goes first | At the end |
|---|---|---|---|
| Open field | `hero-A` | On the empty side of the scene, scene behind the whole screen | The final CTA, over the end of the scene |
| Side stage | `hero-C` | In the half that stays | It stays in view. On mobile, repeat it |
| Object first | `hero-C`, not split: the object large in the center, the words above or below it | Under the headline or under the object. The object is bigger than the text. At 1280px most of it shows | Under the finished object |
| Letter | `hero-B`, one centered `max-w-xl` column | Inside the letter, after a greeting (mock it as `// MOCK` when the copy has none) and at most two short lines | In the last line, as the sign-off |
| Path | `hero-B`, the line starts beside the headline | At the first stop of the line | At the last stop |
| One question | The question. An application puts its hero headline above the first question (no `application.headline`), the custom part beside it (under it on a phone), and the fit part (on a demo request, the quotes) below the form | After the last answer | Same |

In every row but the last, the button still shows on the first phone screen. In Object first, Letter, and Path the custom part can be this first screen.

A page that starts with a video, a calendar, or an episode keeps that block as its first screen. The layout then shapes what comes after. A template keeps its own first screen.

## Custom part

The main page has one part no other page could use. The pages after it need none. It shows the offer working, so it replaces text.

1. Name the one thing the visitor gets or feels.
2. Show it happening. Examples:
   - Email course: an envelope that opens and shows the first lines of Day 1.
   - Bookkeeping: loose receipts that slide into a tidy list.
   - Sleep product: the page itself gets darker as you scroll.
   - Consulting: a messy process map that straightens out.
   - Quiz: a result card that fills in as answers come.
3. Test: put a rival's name on it. If it still fits, pick again.

Build it with HTML, CSS, or inline SVG. No stock icons. Use made-up data only if it is plainly an example, and say "Example" next to it.

## Do not repeat

Before building, write one line: `Layout: <name>. Custom part: <what it does>. Last build: <pair or none known>.`

- Same person, last build known (earlier in the chat, or files in the folder): use a different layout and a different custom part.
- A quiz always uses One question. A second quiz changes only the custom part.
- Two separate funnels in one job: different layout, custom part, and first screen.
- A design system, or the default style, fixes colors, fonts, and corners. It does not fix the layout, so still pick a new one.
- The user names a layout or template: use it. Only the custom part must be new.
