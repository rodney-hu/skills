---
name: design-funnel
description: "Builds a working, deployable React JSX or HTML funnel prototype or brand-matched offer landing page (challenge, course, sprint, bootcamp, workshop). Use when building or mocking up a funnel or landing page."
---

# Design Funnel

Builds deployable, conversion-architecture-correct funnels and offer landing pages from a URL or brief. All copy lives in a single top-level `CONTENT` object so re-branding is a one-block edit.

## Choose the Mode

| Mode | Use When | Reference / Template |
|---|---|---|
| **Mode 1: Multi-Step Funnel Prototype** | Booking funnel, VSL bridge, opt-in → thank you, or full sales flow | [references/content-schemas.md](references/content-schemas.md) |
| **Mode 2: Offer / EEC Landing Page** | Single brand-matched page framed as `challenge`, `course`, `sprint`, `bootcamp`, or `workshop` | [assets/eec-template.jsx](assets/eec-template.jsx), [references/framing-modes.md](references/framing-modes.md), [references/token-mapping.md](references/token-mapping.md), [references/copy-principles.md](references/copy-principles.md) |

---

## Phase 1 — Intake Interview (4 Questions, One Message)

Ask all missing questions together — never stagger them, and skip anything already answered:
1. **Goal** — What should this accomplish? *(collect emails, book calls, sell a course, launch a challenge)*
2. **Offer & Framing** — What is the visitor getting, and (for landing pages) which framing (`challenge` default, `course`, `sprint`, `bootcamp`, `workshop`)?
3. **URL** — Company/brand URL for brand voice, visual tokens, audience language, and proof.
4. **Output format** — React JSX (single `.jsx` file) or standalone HTML (single `.html` file)?

---

## Phase 2 — Brand Research & Auto-Detection

Fetch the URL (or consume `gtm-brand-intel` / `gtm-audience-intel` output if present) and extract: brand name + tagline, core offer/mechanism, primary CTA pattern, audience language, primary pain, proof signals, tone, price signals, and brand colors/typography.

| Primary CTA Signal | Inferred Funnel Category |
|---|---|
| "Book a call", "Schedule", "Apply" | **Sales (Booking)** |
| "Download", "Get free", "Join challenge", "Register" | **Leads** |
| "Buy now", "Get instant access", "Enroll", "Start today" | **Sales (Direct)** |
| "Watch", "Learn", "Get the training", "Free workshop" | **Educational** |

**Category mismatch warnings (warn, recommend, never block):**
- High-ticket ($1k+) Sales funnel without an Educational layer → suggest VSL Bridge / Mini-Training first.
- Free offer in a Sales funnel → suggest Leads category.

---

## Phase 3 — Architecture & Build

### Mode 1: Multi-Step Funnel Prototype
- Select funnel type: **Leads** (Opt-in, Challenge, Webinar), **Educational** (VSL Bridge, Mini-Training, Case Study), or **Sales** (Booking, Long-form Sales, Course Launch).
- Populate `CONTENT` from [references/content-schemas.md](references/content-schemas.md) using real brand language (brackets only for missing data).
- **JSX rules:** single `.jsx`, `page` state for multi-view navigation (no `<a href>` routing), Tailwind utilities only, `onClick` instead of `<form>`, all copy from `CONTENT`, 1-line psychological transition comment at each page switch.
- **HTML rules:** single `.html`, Tailwind Play CDN, `display: none` page toggles, `CONTENT` JS object at top.
- **Mobile & visual defaults:** 375px-safe (`text-3xl` H1, `text-base` body, `w-full md:w-auto` CTAs, `flex-col md:flex-row`), dark zinc system (`#09090b` bg, `#18181b` surface, `#27272a` border) + brand accent (`#6366f1` fallback).

### Mode 2: Offer / EEC Landing Page
- Load [references/framing-modes.md](references/framing-modes.md) to match vocabulary (`challenge` / `course` / `sprint` / `bootcamp` / `workshop`), [references/token-mapping.md](references/token-mapping.md) to extract brand colors/fonts into tokens, and [references/copy-principles.md](references/copy-principles.md) for headline/bullet/CTA craft.
- Start from [assets/eec-template.jsx](assets/eec-template.jsx) and populate every slot in `CONTENT` from brand + audience research.

---

## Phase 4 — Output & Handoff

Deliver the single `.jsx` or `.html` artifact with a brief handoff note:
1. Mode, category/framing, and one-sentence rationale (plus any mismatch warning).
2. Slots populated from brand research vs. remaining `[PLACEHOLDERS]`.
3. Production TODOs (wire form/CTA to email platform, embed calendar/VSL, swap proof screenshots, strip prototype step-nav).

## Constraints
- Never build before intake is complete. Never invent brand copy or metrics (use `[PLACEHOLDERS]`). Never multi-file.
