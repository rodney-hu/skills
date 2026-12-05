---
name: design-skill-packager
description: 'Packages any design system into a portable SKILL.md + DESIGN.md folder (awesome-design-skills / TypeUI format) from either a custom prompt or an existing website URL. Use when "package a design system", "create a design skill", "turn this URL into a design system", "make a SKILL.md and DESIGN.md", or "extract a design skill from [URL]".'
---

# Design Skill Packager

Packages a design direction into the dual-file **Design Skill** format popularized by `bergside/awesome-design-skills`:

- **`SKILL.md`** — AI-agent instruction file (tokens, typography, accessibility, tone, Do/Don't rules, component expectations, QA gates).
- **`DESIGN.md`** — Human-readable companion with YAML token frontmatter, visual overview, rationale, and source notes.

> **Scope boundary:** Use this skill to produce portable `SKILL.md` + `DESIGN.md` instruction packages. Use `design-system-builder` when engineering a coded npm/Tailwind component library with automated lint guards.

---

## Input Contract

Accept either mode (or both — e.g., a URL plus a prompt override like "make it darker"):

| Mode | Required Input | Optional Input |
|---|---|---|
| **Prompt Mode** | Aesthetic brief, brand description, or target audience/vibe | `slug`, `output_dir`, specific fonts/colors |
| **URL Mode** | Live `https://` URL | `slug` (defaults to brand/domain kebab-case), `output_dir`, aesthetic overrides |

**Default `output_dir`:**
- If the user specifies a path, use it.
- If running inside a project repo, default to `./design-system/<slug>/` (or `./skills/<slug>/` if the repo is a skills registry with `skills/index.json`).
- Always confirm or state the destination path clearly in the output.

---

## Workflow

### Step 1 — Detect Input Mode & Gather Inputs

- **URL detected (`http://` / `https://`)** → Run **Mode A (URL Extraction)**.
- **Text prompt only** → Run **Mode B (Prompt Synthesis)**.
- **Both URL + prompt** → Extract from URL first, then apply prompt overrides explicitly and note them in `DESIGN.md`.

### Step 2A — Mode A: Extract Design Evidence from URL

Gather concrete visual evidence before writing a single token. Never invent observed values.

1. **Scrape & inspect the page** (use the best available tool in order):
   - **Preferred:** Firecrawl (`firecrawl` / `firecrawl-scrape` / `firecrawl-website-design-clone`) to capture rendered DOM, CSS variables, computed styles, fonts, and copy.
   - **Fallback 1:** Browser subagent / DevTools inspection to read computed `backgroundColor`, `color`, `fontFamily`, `fontSize`, `borderRadius`, and `padding`/`gap` on `body`, `h1`, primary CTA, nav, and cards.
   - **Fallback 2:** Fetch HTML + linked stylesheets and parse CSS custom properties, `@font-face` / Google Fonts links, and utility tokens.
2. **Map extracted evidence to the canonical token set:**
   - `surface` (page background), `text` (dominant body ink), `primary` (main brand/CTA fill), `secondary` (supporting surface or accent).
   - `success`, `warning`, `danger` — extract if present; if the target is a marketing page without status colors, derive harmonious WCAG-passing semantic tokens and label them `(inferred)` in `DESIGN.md`.
   - `typography`: primary body font, display/heading font, monospace font (default to `JetBrains Mono` if none observed, labeled inferred), type scale (`14/16/18/24/32/40` or observed), and font weights.
   - `rounded` (`sm`, `md`) and `spacing` (`8pt baseline grid`, `4/8/12/16/24/32`, or density mode).
   - `writing tone` & `visual style` tags derived from actual headline/CTA copy and layout density.
3. **Record provenance:** Save the source URL and extraction date in `DESIGN.md` under `## Source & Provenance`.

### Step 2B — Mode B: Synthesize Design System from Custom Prompt

If the prompt is missing critical anchors (e.g., "make it look good"), ask at most 2 concise clarifying questions (light vs. dark surface, primary personality/audience). Otherwise proceed directly:

1. **Anchor the visual metaphor** in one concrete sentence (surfaces, ink, accent hierarchy, and layout rhythm — no vague adjectives alone).
2. **Choose a disciplined palette:**
   - 1 `surface`, 1 `text`, 1 `primary`, 1 `secondary`, plus 3 semantic status tokens (`success`, `warning`, `danger`).
   - Verify WCAG 2.2 AA contrast:
     - `text` on `surface` ≥ 4.5:1
     - Button label (`#FFFFFF` or `#111827`) on `primary` ≥ 4.5:1
3. **Choose typography** (max 2–3 families: `primary`, `display`, `mono`), a clear 6-step type scale, border radii (`sm`, `md`), and a baseline spacing scale.
4. **Define voice & guardrails:** 3–8 writing tone traits, 6 concrete `Do` rules, and 6 paired `Don't` anti-patterns specific to this aesthetic (not generic filler).

### Step 3 — Generate the Dual-File Package

Read `references/templates.md` and write both files into `<output_dir>/<slug>/`:

1. **`<output_dir>/<slug>/SKILL.md`**
   - YAML frontmatter: `name`, `description`, `license: MIT`, `metadata.author`.
   - Managed sections: Mission, Brand, Style Foundations, Accessibility (WCAG 2.2 AA), Writing Tone, Rules: Do, Rules: Don't, Expected Behavior, Guideline Authoring Workflow, Required Output Structure, Component Rule Expectations, Quality Gates, Example Constraint Language.
   - Tailor Brand, Style Foundations, Writing Tone, and Do/Don't rules specifically to the packaged system.
2. **`<output_dir>/<slug>/DESIGN.md`**
   - YAML frontmatter: `name`, `colors` (`primary`, `secondary`, `surface`, `text`, `success`, `warning`, `danger`, `neutral`), `typography` (`h1`, `body-md`, `label-caps`, `sourceScale`, `weights`), `rounded` (`sm`, `md`), `spacing` (`sm`, `md`, `sourceScale`).
   - Body sections: `## Overview`, `## Style Foundations`, `## Colors`, `## Source & Provenance` (URL + observed vs. inferred notes, or prompt brief).
3. **Registry index (conditional):**
   - If `<output_dir>` already contains an `index.json` (TypeUI / `awesome-design-skills` layout), offer or update the `<slug>` entry:
     ```json
     "<slug>": {
       "slug": "<slug>",
       "name": "<Display Name>",
       "skillPath": "skills/<slug>/SKILL.md"
     }
     ```

### Step 4 — Quality Gate Check (Mandatory Before Finishing)

Verify every item before reporting completion:

- [ ] **Token parity:** Every hex color, font family, type scale, and spacing value in `SKILL.md` matches `DESIGN.md` verbatim.
- [ ] **Contrast pass:** `text` on `surface` and CTA label on `primary` meet WCAG 2.2 AA (≥ 4.5:1 normal text).
- [ ] **No ungrounded URL claims:** In URL mode, inferred tokens (like status colors or mono font) are explicitly marked as inferred in `DESIGN.md`.
- [ ] **Valid YAML frontmatter** in both `SKILL.md` and `DESIGN.md`.
- [ ] **Specificity:** At least 2 Do/Don't rules are specific to this design system's actual aesthetic (not boilerplate).

---

## Output Summary Format

When done, reply concisely with:
1. Clickable links to the created `SKILL.md` and `DESIGN.md`.
2. A compact token summary (Surface / Text / Primary / Secondary hexes + Primary/Display/Mono fonts).
3. How to activate it (copy/link `<slug>/` into `.claude/skills/` or `~/.gemini/config/skills/`, or reference `SKILL.md` directly in prompts).
