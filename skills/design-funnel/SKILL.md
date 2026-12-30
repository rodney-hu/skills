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
| Style | Design system, inspiration (URL or screenshot), a plain description, or the words "default style" | Pick from the library (Step 4.2). Never the default unless asked |
| Style reference | Optional visual grammar or category style (editorial, bento, brutalist, etc., or a style guide doc). Named styles are in `design-system/references/awesome-design-skills/INDEX.md` | None, unless the menu runs (Step 4.2). Use default rules in `design-rules.md` |
| Template | A file in `references/templates/` | None. Pick a layout instead |
| Format | React JSX or standalone HTML | The template's file type, else HTML. Say so |

- Another skill sent a fixed brief, or no one can answer: ask nothing. Assume, and list what you assumed.
- The user asks you to write copy ("write me a sales page"), not to build or mock up: do not build. Point to `copy-asset`, ask for the missing facts, and offer to build after.
- **Real page or mockup.** Real: it will go live or be shown to its visitors, or the user gave finished copy. Mockup: the user says mockup, draft, or test, or gave no copy and no launch plan. The user's own word wins: "mock this up" with finished copy is a mockup. Every rule that says "real page" or "mockup" means this.
- What the user asks for wins over any table here. Say in one line what you would do instead. A brief from another skill counts as the user.

## Step 2: Route

| When | Load |
|---|---|
| Always: funnel type, page set, `CONTENT` slots | `references/page-schemas.md` |
| Always: blocks, page recipes, and page rules | `references/sections/README.md`, then only the block files your page uses |
| Always: word limits, space, type, color | `references/design-rules.md` |
| Always: page shape, first screen, custom part | `references/layouts.md` |
| Always: JSX/HTML rules, mobile, and marks | `references/build-rules.md` |
| Always: base fade-up (scroll section only if needed) | `references/motion.md` |
| Always: turning the style input or menu picks into tokens (its default block only for "default style") | `references/style-tokens.md` |
| Only when starting from a saved template | `references/templates/README.md`, then the template |

## Step 3: Fill pre-build gaps with other skills

Call a skill only when its row is true, in order.

| When | Call | Give it | Take back |
|---|---|---|---|
| No copy, and the page is real | `copy-asset` | Audience, offer, page type, proof, limits from `design-rules.md` | Copy file |
| No copy on a mockup, or a small gap in given copy | None | | Mock text (Rule 3) |
| Copy is over a limit, and user did not say "word for word" | `copy-edit` (Point edit) | Long parts, extra sections, limits (limits win over smallest-edit) | Cut copy + list of cuts |
| User gave a site or brand to reuse as a system, and it is not in the brand library | `design-system` | URL or brief | Tokens or DESIGN.md |

If a skill is missing: note it in the handoff and continue. Without `copy-asset`, use mock text. Without `copy-edit`, keep the copy, run the checker with `--verbatim`, and list the long parts.

## Step 4: Build

1. **Shape.** Pick a layout and a custom part from `layouts.md` and write its one-line note. Use a template from `references/templates/` only when asked; then keep its layout.
2. **Style.** Turn the style input into tokens with `style-tokens.md`. Priority: design system, inspiration, description. **No style input, only a library brand or style name, or the user wants options:** follow `design-system/references/design-menu.md`: name the category, show 3 brand designs and 3 design styles, recommend one pair, and wait. One pick already named: keep it and offer only the missing one. Nobody can answer (a brief from another skill, or the user is away): with no pick named, take the recommended pair; with one pick named, follow "Style only" or "Brand only" in the menu. Say why in the handoff. Read only the chosen `DESIGN.md` files, and copy the look, never the brand marks. Use the default tokens only when the user says "default style". If a `Style reference` is also given, brand tokens own material (colors, fonts, radius) and the style reference owns visual grammar (grid, framing, borders, surface feel); `layouts.md` still owns funnel shape.
3. **Copy.** Map given copy into `CONTENT`. For "word for word", keep all copy and its own labels, and list long parts. Fill gaps per `page-schemas.md`.
4. **Build** the page following `design-rules.md`, `motion.md`, and `build-rules.md`. Move and resize `sections/` blocks to fit the layout.
5. **Check.** Run `python3 scripts/check_funnel.py <page> --type <type>` (`--type` is the first page in the file; `--verbatim` for "word for word" or missing `copy-edit`) and fix every error. On real pages, also run with `--final` to capture remaining placeholders or unapproved `// MOCK` errors for the launch list. Open at 375px and 1280px and verify the visual check in `design-rules.md`.
6. **Review.** Run the review rules of `ui-ux-pro-max` on the built page: read its `quick-reference.md` (sections 1 to 3) and fix every miss. If it is not installed, say so in the handoff.
7. **Handoff.** Write the handoff note (Output section below), including the `--final` launch list on real pages.
8. **Grade (real pages, or when asked).** Call `build-eval` (Gate, design) with the page path, handoff path, and goal, and fix every fail (updating the handoff if anything changes). If `build-eval` is unavailable, run Step 4.5 yourself and note in the handoff that no separate reviewer graded it.

## Rules

1. **Build only.** Never rewrite given copy yourself. Cuts go through `copy-edit`. If copy is weak or missing a section, note it in the handoff and point to `copy-asset`.
2. **One funnel, one file, one CONTENT object.** Every visible word comes from `CONTENT`. Two offers: two files.
3. **Copy order: given copy first, then mock, then placeholder.** Mark made-up text `// MOCK` in `CONTENT`. Never mock proof, numbers, names, prices, dates, links, or real-product advice: use `[PLACEHOLDERS]`. Exception: example data inside the custom part (marked `// MOCK` with "Example" next to it, or `// MOCK ok` when a brief from another skill approves it). Small working labels (field labels, errors, alt text, link names) use `// MOCK ok`. Full mark rules live in `references/build-rules.md`.
4. **Never fake proof.** No invented testimonials, counts, logos, or results, even as mock.
5. **Style from input, not taste.** Use given tokens as-is. If a text pair fails 4.5:1, use the nearest given color that passes and note it. No style input: pick from the library (Step 4.2). "Default style" said by the user: use the default tokens in `style-tokens.md`; layout and custom part create the difference.
6. **Read URLs with Firecrawl first** (`firecrawl_scrape` with `branding` and `screenshot`). Fallback: WebFetch, or ask for a screenshot.
7. **Less, with more space.** One idea per screen. If a page feels full, delete a mock part (given copy is cut only by `copy-edit`). Mobile first: every page works at 375px.
8. **One CTA target per page.** It can repeat, never split. Each `data-page` view is a page; quiz answers, back links, "no thanks" links, and a second payment plan to the same checkout are not separate CTAs.

## Output

The single `.jsx` or `.html` file, then a short handoff note:

1. Funnel type and why, pages built, layout and custom part, template if used, style source (and style reference if used), and any category warning.
2. Skills called, and any that were missing. Copy status: which `CONTENT` slots are given copy, `// MOCK`, or `[PLACEHOLDER]`.
3. Production to-dos: wire forms and CTAs, embed calendar or video, add real proof, remove prototype step nav.

Done when: the file runs with no errors, `check_funnel.py` passes as a draft, the `design-rules.md` check passes, every visible word is in `CONTENT`, given copy is unchanged except for listed cuts, no proof is invented, every mock is marked, the page works at 375px, the `ui-ux-pro-max` review is done, the style is not the default unless the user asked for it, and the handoff lists every placeholder.

## Pairs with

`copy-asset` (writes the copy first) · `gtm-campaign-brief` (plan and asset list) · `design-system` (style input: DESIGN.md or tokens CSS, and its brand and style libraries) · `ui-ux-pro-max` (review rules) · `copy-edit` (cuts long copy) · `copy-offer` (when the offer or price is unclear) · `build-eval` (grades the page)
