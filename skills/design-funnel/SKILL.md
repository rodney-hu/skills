---
name: design-funnel
description: "Picks the right funnel type, then builds a calm, short, working HTML or React JSX funnel or landing page from copy you give it (or mock text) and a style (design system, inspiration, or a plain description). Use when building or mocking up a funnel or landing page; not for writing the copy (use copy-asset) or making a design system (use design-system)."
---

# Design Funnel

Builds the funnel. It does not write the copy. Copy in (or mock text), style in, one working `.html` or `.jsx` file out. All words live in one `CONTENT` object at the top, so swapping copy is a one-block edit.

**Not for:** writing headlines, emails, or page copy (use `copy-asset`), making, auditing, or packaging a design system (use `design-system`), planning the campaign (use `gtm-campaign-brief`).

## Step 1: Intake (one message)

Ask only for what is missing. Skip anything already given.

| Input | Accepts | If missing |
|---|---|---|
| Goal | Collect emails, book calls, sell, educate | Infer from the button (`page-schemas.md`) |
| Offer | What they get, and the price if there is one | Ask |
| Audience | One named group | Ask |
| Traffic | Where visitors come from: ads, email, social, referral | Assume cold, and say so |
| Build | Which funnel type or pages | Pick with `page-schemas.md` and say why |
| Copy | `copy-asset` output, `gtm-campaign-brief` JSON, pasted text, a doc | See Step 3 |
| Style | Design system, inspiration (URL or screenshot), or a plain description | See Step 3 |
| Template | A file in `references/templates/` | None. Pick a layout instead |
| Format | React JSX or standalone HTML | The template's file type, else HTML. Say so |

- Another skill sent a fixed brief, or no one can answer: ask nothing. Assume, and list what you assumed.
- The user asks you to write copy ("write me a sales page"), not to build or mock up: do not build. Point to `copy-asset`, ask for the missing facts, and offer to build after.
- **Real page or mockup.** Real: it will go live or be shown to its visitors, or the user gave finished copy. Mockup: the user says mockup, draft, or test, or gave no copy and no launch plan. The user's own word wins: "mock this up" with finished copy is a mockup. Every rule that says "real page" or "mockup" means this.
- What the user asks for wins over any table here. Say in one line what you would do instead. A brief from another skill counts as the user.

## Step 2: Route

| Need | Load |
|---|---|
| Pick funnel type, page set, CONTENT slots | `references/page-schemas.md` |
| What works on each page type, with sources | `references/best-practices.md`: "Every page" and the rows you build |
| Compose the page from tested blocks and page recipes | `references/sections/README.md`, then the block files it lists |
| Word limits, space, type, color, closing check | `references/design-rules.md` |
| Page shape and custom part | `references/layouts.md` |
| Movement | `references/motion.md` |
| JSX or HTML build rules, mobile rules | `references/build-rules.md` |
| Turn a style input into tokens | `references/style-tokens.md` |
| Start from a saved layout | `references/templates/README.md`, then the template |

## Step 3: Fill the gaps with other skills

Call a skill only when its row is true. Go down the table in order.

| When | Call | Give it | Take back |
|---|---|---|---|
| No copy, and the page is real | `copy-asset` | Audience, offer, page type, proof, word limits from `design-rules.md` | Copy file |
| No copy and a quick mockup, or a small gap in given copy | None | | Mock text (Rule 3) |
| Copy is over a word or section limit, and the user did not say "word for word" | `copy-edit`, Point edit | The long parts, the extra sections, and the limits. The limits win over its "smallest edit" rule | Cut copy. List the cuts |
| User gave a site or brand to match, and wants a system to reuse | `design-system` | URL or brief | Tokens or DESIGN.md |
| Any other style, or none | None | | Tokens from `style-tokens.md` |
| The custom part needs one timeline with several pinned steps | `gsap` | The effect and its end state | Script for that part |
| Page is built, and it is real work (not a mockup) | `build-eval`, Gate, design | Page path and the goal | Verdict. Fix every fail |

A skill is not installed, or cannot run here: say so in the handoff and go on. Without `copy-asset`, use mock text. Without `copy-edit`, keep the copy, run the checker with `--verbatim`, and list the long parts. Without `build-eval`, run Step 4's check yourself and say no one else graded it.

## Step 4: Build

1. **Shape.** Pick a layout and a custom part from `layouts.md` and write its one-line note. Use a file from `references/templates/` only when the user names it or asks for a quick start; then keep its layout.
2. **Style.** Turn the style input into tokens with `style-tokens.md`. Order when several are given: design system, then inspiration, then description, then default.
3. **Copy.** Map given copy into `CONTENT`. The user said "word for word": keep it all, use its own labels as headings, and list the long parts. Fill gaps by "Gaps in the copy" in `page-schemas.md`.
4. **Build** the page, following `design-rules.md`, `motion.md`, and `build-rules.md`. Parts from `sections/` are a start. Move and resize them to fit the layout.
5. **Check.** Run `python3 scripts/check_funnel.py <page> --type <type>` (the type of the first page in the file: a booking funnel is `bridge`) and fix every error (`--verbatim` for "word for word" copy, or when `copy-edit` is missing). Then open the page at 375px and 1280px and go through the closing check in `design-rules.md`.
6. **Launch.** Real page: run it again with `--final`. It stops on open blanks and on mock text no one approved. Those errors are the user's launch list: put them in the handoff and leave the marks in. Approved mock text is marked `// MOCK ok`.

## Rules

1. **Build only.** Never rewrite given copy yourself. Cuts go through `copy-edit`. If copy is weak or missing a section, say so in the handoff and point to `copy-asset`.
2. **One funnel, one file, one CONTENT object.** Every visible word comes from `CONTENT`. Two offers: two files.
3. **Copy order: given copy first, then mock, then placeholder.** Mock text fits the page and is marked `// MOCK` in `CONTENT`. Proof, numbers, names, prices, dates, and links that nobody gave you are `[PLACEHOLDERS]`, never mocked. One exception: example data inside the custom part, marked `// MOCK`, with "Example" next to it. A brief from another skill, with no user to ask, approves that example data: mark it `// MOCK ok` and list it. Never make up advice or lines and say they come from the user's real product: ask for them, or use a placeholder. A caption inside the custom part counts as example data. Small working labels (field label, error text, "Example", link names, alt text) are marked `// MOCK ok`: they need no approval, may be added to "word for word" copy, and get one shared line in the handoff.
4. **Never fake proof.** No invented testimonials, counts, logos, or results, even as mock.
5. **Style from input, not taste.** Use the given tokens exactly. One exception: a text pair under 4.5:1. Then use the nearest given color that passes, and say so. No style input, or "default style": use the default tokens in `style-tokens.md` as they are. The layout and custom part make the page different.
6. **Read URLs with Firecrawl first** (`firecrawl_scrape` with `branding` and `screenshot` formats). Fallback: WebFetch, or ask for a screenshot.
7. **Less, with more space.** One idea per screen. When a page feels full, delete a mock part. Given copy is cut only by `copy-edit`. Mobile first: every page works at 375px.
8. **One CTA target per page.** It can repeat, never split. Each `data-page` view counts as a page. Quiz answers, a back link, and a "no thanks" link are not CTAs. A second payment plan goes to the same checkout.

## Output

The single `.jsx` or `.html` file, then a short handoff note:

1. Funnel type and why, pages built, layout and custom part, template if used, style source, and any category warning.
2. Skills called, and any that were missing. Copy status: which `CONTENT` slots are given copy, `// MOCK`, or `[PLACEHOLDER]`.
3. Production to-dos: wire forms and CTAs, embed calendar or video, add real proof, remove prototype step nav.

Done when: the file runs with no errors, `check_funnel.py` passes as a draft, the `design-rules.md` check passes, every visible word is in `CONTENT`, given copy is unchanged except for listed cuts, no proof is invented, every mock is marked, the page works at 375px, and the handoff lists every placeholder.

## Pairs with

`copy-asset` (writes the copy first) · `gtm-campaign-brief` (plan and asset list) · `design-system` (style input: DESIGN.md or tokens CSS) · `copy-edit` (cuts long copy) · `copy-offer` (when the offer or price is unclear) · `build-eval` (grades the page)
