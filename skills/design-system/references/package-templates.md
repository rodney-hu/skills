# Package templates

Fill both templates for stop 2. Keep the headings and front matter keys exactly as they are, so the output stays compatible with the TypeUI / `bergside/awesome-design-skills` registry format. Every value in `SKILL.md` must match `DESIGN.md`, which is the source of truth.

---

## Template 1: `<slug>/SKILL.md`

```markdown
---
name: <slug>
description: <One-sentence summary of the aesthetic, surface/color character, and ideal use cases.>
license: MIT
metadata:
  author: <your-handle>
  source: <url-or-custom-prompt>
---

<!-- TYPEUI_SH_MANAGED_START -->
# <Display Name> Design System Skill (Universal)

## Mission
You are an expert design-system guideline author for <Display Name>.
Create practical, implementation-ready guidance that can be directly used by engineers and designers.

## Brand
<2-3 sentences capturing the visual philosophy, surface/ink relationship, layout rhythm, and intended product feel.>

## Style Foundations
- Visual style: <comma-separated tags, e.g. modern, minimal, high-contrast>
- Typography scale: <e.g. 14/16/18/24/32/40> | Fonts: primary=<Primary Font>, display=<Display Font>, mono=<Mono Font> | weights=<e.g. 400, 500, 600, 700>
- Color palette: <palette strategy, e.g. warm parchment with ink-black primary> | Tokens: primary=<#HEX>, secondary=<#HEX>, success=<#HEX>, warning=<#HEX>, danger=<#HEX>, surface=<#HEX>, text=<#HEX>
- Spacing scale: <e.g. 8pt baseline grid | 4/8/12/16/24/32>

## Accessibility
WCAG 2.2 AA, keyboard-first interactions, visible focus states, semantic HTML before ARIA, screen-reader tested labels, reduced-motion support, 44px+ touch targets, high-contrast support

## Writing Tone
<comma-separated voice traits, e.g. concise, confident, direct, low-jargon>

## Rules: Do
- prefer semantic tokens over raw hex or arbitrary values
- preserve clear typographic and visual hierarchy
- keep interaction states explicit (default, hover, focus-visible, active, disabled)
- design for empty, loading, and error states
- <aesthetic-specific do rule 1 anchored to a token or threshold>
- <aesthetic-specific do rule 2 anchored to a token or threshold>

## Rules: Don't
- avoid low-contrast text (never below 4.5:1 for body text)
- avoid inconsistent spacing outside the baseline scale
- avoid decorative motion without functional purpose
- avoid ambiguous labels or inaccessible hit areas (<44px)
- <aesthetic-specific don't rule 1 paired with do rule above>
- <aesthetic-specific don't rule 2 paired with do rule above>

## Expected Behavior
- Follow the foundations first, then component consistency.
- When uncertain, prioritize accessibility and clarity over novelty.
- Provide concrete defaults and explain trade-offs when alternatives are possible.
- Keep guidance opinionated, concise, and implementation-focused.

## Guideline Authoring Workflow
1. Restate the design intent in one sentence before proposing rules.
2. Define tokens and foundational constraints before component-level guidance.
3. Specify component anatomy, states, variants, and interaction behavior.
4. Include accessibility acceptance criteria and content-writing expectations.
5. Add anti-patterns and migration notes for existing inconsistent UI.
6. End with a QA checklist that can be executed in code review.

## Required Output Structure
When generating design-system guidance, use this structure:
- Context and goals
- Design tokens and foundations
- Component-level rules (anatomy, variants, states, responsive behavior)
- Accessibility requirements and testable acceptance criteria
- Content and tone standards with examples
- Anti-patterns and prohibited implementations
- QA checklist

## Component Rule Expectations
- Define required states: default, hover, focus-visible, active, disabled, loading, error (as relevant).
- Describe interaction behavior for keyboard, pointer, and touch.
- State spacing, typography, and color-token usage explicitly.
- Include responsive behavior and edge cases (long labels, empty states, overflow).

## Quality Gates
- No rule should depend on ambiguous adjectives alone; anchor each rule to a token, threshold, or example.
- Every accessibility statement must be testable in implementation.
- Prefer system consistency over one-off local optimizations.
- Flag conflicts between aesthetics and accessibility, then prioritize accessibility.

## Example Constraint Language
- Use "must" for non-negotiable rules and "should" for recommendations.
- Pair every do-rule with at least one concrete don't-example.
- If introducing a new pattern, include migration guidance for existing components.

<!-- TYPEUI_SH_MANAGED_END -->
```

---

## Template 2: `<slug>/DESIGN.md`

```markdown
---
name: <Display Name>
colors:
  primary: "<#HEX>"
  secondary: "<#HEX>"
  success: "<#HEX>"
  warning: "<#HEX>"
  danger: "<#HEX>"
  surface: "<#HEX>"
  text: "<#HEX>"
  neutral: "<#HEX>"
typography:
  h1:
    fontFamily: "<Display Font>"
    fontSize: 2.5rem
  body-md:
    fontFamily: "<Primary Font>"
    fontSize: 1rem
  label-caps:
    fontFamily: "<Mono Font>"
    fontSize: 0.875rem
  sourceScale: "<e.g. 14/16/18/24/32/40>"
  weights: "<e.g. 400, 500, 600, 700>"
rounded:
  sm: <e.g. 4px>
  md: <e.g. 8px>
spacing:
  sm: <e.g. 8px>
  md: <e.g. 16px>
  sourceScale: "<e.g. 8pt baseline grid>"
---

## Overview

<Concise 1-3 sentence summary of the visual direction, target audience, and intended feel.>

## Style Foundations

- **Visual style:** <comma-separated tags>
- **Typography scale:** <scale>
- **Typography fonts:** primary=<Primary Font>, display=<Display Font>, mono=<Mono Font>
- **Typography weights:** <weights>
- **Color palette:** <palette strategy>
- **Spacing scale:** <spacing scale>

## Colors

- **Primary (<#HEX>):** <Role and usage rationale.>
- **Secondary (<#HEX>):** <Role and usage rationale.>
- **Success (<#HEX>):** <Observed or inferred semantic token.>
- **Warning (<#HEX>):** <Observed or inferred semantic token.>
- **Danger (<#HEX>):** <Observed or inferred semantic token.>
- **Surface (<#HEX>):** <Page/canvas surface token.>
- **Text (<#HEX>):** <Primary body text ink; WCAG contrast ratio vs. Surface.>
- **Neutral (<#HEX>):** Derived from the surface token for registry compatibility.

## Source & Provenance

- **Mode:** <URL Extraction | Custom Prompt | URL + Prompt Override>
- **Source:** <Exact URL or concise prompt summary>
- **Date:** <YYYY-MM-DD>
- **Notes:** <List any inferred tokens vs. directly observed values, plus maintenance notes.>
```
