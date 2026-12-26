---
name: design-funnel
description: "Builds a working React JSX or HTML funnel prototype or offer landing page from copy you give it (or mock text) and a style (design system, inspiration, or a plain description), with optional templates. Use when building or mocking up a funnel or landing page; not for writing the copy (use copy-asset) or making a design system (use design-system)."
---

# Design Funnel

Builds the funnel. It does not write the copy. Copy in (or mock text), style in, one working `.jsx` or `.html` file out. All words live in one `CONTENT` object at the top, so swapping copy is a one-block edit.

**Not for:** writing headlines, emails, or page copy (use `copy-asset`), making, auditing, or packaging a design system (use `design-system`), planning the campaign (use `gtm-campaign-brief`).

## Step 1: Intake (one message)

Ask only for what is missing. Skip anything already given.

| Input | Accepts | If missing |
|---|---|---|
| Goal | Collect emails, book calls, sell, educate | Infer from the CTA (Step 2) |
| Build | Multi-step funnel or single offer page, and which pages | Ask |
| Copy | `copy-asset` output, `gtm-campaign-brief` JSON, pasted text, a doc | Mock text (Rule 3) |
| Style | Design system, inspiration (URL or screenshot), or a plain description | Default palette in `references/style-tokens.md` |
| Template | A file in `references/templates/` | None. Pick a layout instead |
| Format | React JSX or standalone HTML | Ask |

## Step 2: Route

| Need | Load |
|---|---|
| Pick funnel type, page set, CONTENT slots | `references/page-schemas.md` |
| Compose the page from tested blocks and page recipes | `references/sections/README.md`, then the block files it lists |
| Word limits, space, type, color, closing check | `references/design-rules.md` |
| Page shape and custom part | `references/layouts.md` |
| Movement | `references/motion.md` |
| JSX or HTML build rules, mobile rules | `references/build-rules.md` |
| Turn a style input into tokens | `references/style-tokens.md` |
| Start from a saved layout | `references/templates/README.md`, then the template |

CTA to funnel category, when the goal is not stated:

| CTA says | Category |
|---|---|
| "Book a call", "Schedule", "Apply" | Sales (Booking) |
| "Download", "Get free", "Join", "Register" | Leads |
| "Buy now", "Enroll", "Get instant access" | Sales (Direct) |
| "Watch", "Get the training", "Free workshop" | Educational |

Warn, recommend, never block: a $1k+ sales funnel with no educational step (suggest a VSL bridge or mini-training first); a free offer in a sales funnel (suggest Leads).

## Step 3: Build

1. **Shape.** Pick a layout and a custom part from `layouts.md` and write its one-line note. Use a file from `references/templates/` only when the user names it or asks for a quick start; then keep its layout.
2. **Style.** Turn the style input into tokens with `style-tokens.md`. Order when several are given: design system, then inspiration, then description, then default.
3. **Copy.** Map given copy into `CONTENT`. Over a word limit: send it to `copy-edit` to cut, and list the cuts in the handoff. The user said "word for word": keep it all and list the long parts. Fill gaps with mock text or placeholders (Rule 3).
4. **Build** the page, following `design-rules.md`, `motion.md`, and `build-rules.md`. Parts from `sections/` are a start. Move and resize them to fit the layout.
5. **Check.** Run `python3 scripts/check_funnel.py <page> --type <type>` (add `--final` when it will be shared) and fix every error. Then open the page at 375px and 1280px and go through the closing check in `design-rules.md`.

## Rules

1. **Build only.** Never rewrite given copy yourself. Cuts go through `copy-edit`. If copy is weak or missing a section, say so in the handoff and point to `copy-asset`.
2. **One file, one CONTENT object.** Every visible word comes from `CONTENT`. Never multi-file.
3. **Copy order: given copy first, then mock, then placeholder.** Mock text fits the page and is marked `// MOCK` in `CONTENT`. Proof, numbers, names, prices, dates, and links are always `[PLACEHOLDERS]`, never mocked.
4. **Never fake proof.** No invented testimonials, counts, logos, or results, even as mock.
5. **Style from input, not taste.** Use the given tokens exactly. Only fall back to the default palette when no style input exists.
6. **Read URLs with Firecrawl first** (`firecrawl_scrape` with `branding` and `screenshot` formats). Fallback: WebFetch, or ask for a screenshot.
7. **Less, with more space.** One idea per screen. When a page feels full, delete a part. Mobile first: every page works at 375px.
8. **One CTA target per page.** It can repeat, never split.

## Output

The single `.jsx` or `.html` file, then a short handoff note:

1. Funnel type and pages built, layout and custom part, template if used, style source, and any category warning.
2. Copy status: which `CONTENT` slots are given copy, `// MOCK`, or `[PLACEHOLDER]`.
3. Production to-dos: wire forms and CTAs, embed calendar or video, add real proof, remove prototype step nav.

Done when: the file runs with no errors, `check_funnel.py` passes, the `design-rules.md` check passes, every visible word is in `CONTENT`, given copy is unchanged except for listed cuts, no proof is invented, every mock is marked, the page works at 375px, and the handoff lists every placeholder.

## Pairs with

`copy-asset` (writes the copy first) · `gtm-campaign-brief` (plan and asset list) · `design-system` (style input: DESIGN.md or tokens CSS) · `copy-edit` (polish copy before the build)
