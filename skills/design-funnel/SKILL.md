---
name: design-funnel
description: "Builds a working React JSX or HTML funnel prototype or offer landing page from copy you give it (or mock text) and a style (design system, inspiration, or a plain description), with optional templates. Use when building or mocking up a funnel or landing page; not for writing the copy (use copy-funnel) or making a design system (use design-system)."
---

# Design Funnel

Builds the funnel. It does not write the copy. Copy in (or mock text), style in, one working `.jsx` or `.html` file out. All words live in one `CONTENT` object at the top, so swapping copy is a one-block edit.

**Not for:** writing headlines, emails, or page copy (use `copy-funnel`), making, auditing, or packaging a design system (use `design-system`), planning the campaign (use `gtm-campaign-brief`).

## Step 1: Intake (one message)

Ask only for what is missing. Skip anything already given.

| Input | Accepts | If missing |
|---|---|---|
| Goal | Collect emails, book calls, sell, educate | Infer from the CTA (Step 2) |
| Build | Multi-step funnel or single offer page, and which pages | Ask |
| Copy | `copy-funnel` output, `gtm-campaign-brief` JSON, pasted text, a doc | Mock text (Rule 3) |
| Style | Design system, inspiration (URL or screenshot), or a plain description | Default palette in `references/style-tokens.md` |
| Template | A file in `references/templates/`, or "none" | Pick the closest match, or build from schemas |
| Format | React JSX or standalone HTML | Ask |

## Step 2: Route

| Need | Load |
|---|---|
| Pick funnel type, page set, CONTENT slots | `references/page-schemas.md` |
| Compose the page from tested blocks and page recipes | `references/sections/README.md`, then the block files it lists |
| Look and spacing rules (type, 8px grid, color, rhythm, buttons) | `references/design-rules.md` |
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

1. **Template.** List `references/templates/`. Use the one that matches the funnel type and pages. Keep its layout and section order. No match: use the page recipe in `sections/README.md`.
2. **Style.** Turn the style input into tokens with `style-tokens.md`. Order when several are given: design system, then inspiration, then description, then default.
3. **Copy.** Map given copy into `CONTENT` word for word. Fill gaps with mock text or placeholders (Rule 3).
4. **Build** the page from section blocks, following `design-rules.md` and `build-rules.md`. Do not invent layouts the library already has. A new layout is fine only when no block fits, and it still follows `design-rules.md`.
5. **Check** `design-rules.md`'s closing check and the done list below.

## Rules

1. **Build only.** Never rewrite given copy. If copy is weak or missing a section, say so in the handoff and point to `copy-funnel`.
2. **One file, one CONTENT object.** Every visible word comes from `CONTENT`. Never multi-file.
3. **Copy order: given copy first, then mock, then placeholder.** Mock text fits the page and is marked `// MOCK` in `CONTENT`. Proof, numbers, names, prices, dates, and links are always `[PLACEHOLDERS]`, never mocked.
4. **Never fake proof.** No invented testimonials, counts, logos, or results, even as mock.
5. **Style from input, not taste.** Use the given tokens exactly. Only fall back to the default palette when no style input exists.
6. **Read URLs with Firecrawl first** (`firecrawl_scrape` with `branding` and `screenshot` formats). Fallback: WebFetch, or ask for a screenshot.
7. **Blocks and rules first.** Build from `sections/` and `design-rules.md`. Mobile first: every page works at 375px.
8. **One CTA target per page.** It can repeat, never split.

## Output

The single `.jsx` or `.html` file, then a short handoff note:

1. Funnel type and pages built, template used (or "none"), style source, and any category warning.
2. Copy status: which `CONTENT` slots are given copy, `// MOCK`, or `[PLACEHOLDER]`.
3. Production to-dos: wire forms and CTAs, embed calendar or video, add real proof, remove prototype step nav.

Done when: the file runs with no errors, it passes the `design-rules.md` check, every visible word is in `CONTENT`, given copy is unchanged, no proof is invented, every mock is marked, the page works at 375px, and the handoff lists every placeholder.

## Pairs with

`copy-funnel` (writes the copy first) · `gtm-campaign-brief` (plan and asset list) · `design-system` (style input: DESIGN.md or tokens CSS) · `copy-edit` (polish copy before the build)
