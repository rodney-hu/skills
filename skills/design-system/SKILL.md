---
name: design-system
description: "Pulls a design system from a website or builds one from a brief, packages it as a portable SKILL.md + DESIGN.md pair, and optionally ships it as code (tokens CSS, Tailwind preset, guard script). Also audits an existing system. Use when asked for a design system, style guide, design tokens, brand colors and fonts from a site, a design skill, or to harden a component library; not for building pages (use design-funnel)."
---

# Design System

Gets a look, writes it down once, and keeps it from drifting. One flow with three stops. Most runs stop at stop 2.

1. **Get the style** from a URL or a text brief.
2. **Package it** as `<slug>/SKILL.md` (rules for agents) + `<slug>/DESIGN.md` (tokens and the why, for people and other skills).
3. **Ship it as code** (optional): tokens CSS, Tailwind preset, guard script, npm package.

**Not for:** building funnels or landing pages (use `design-funnel`), brand offer, niche, or voice (use `research-brand`), writing UI copy (use `copy-asset`).

## Step 1: Intake (one message)

Ask only for what is missing. At most 2 questions if a brief is vague (light or dark surface, who it is for).

| Input | Why |
|---|---|
| Source | A live URL, a text brief, or both (URL first, then brief as overrides) |
| References | 1 to 3 screenshots or sites. Examples, not adjectives: "modern and clean" says nothing |
| Slug + output folder | Default `./design-system/<slug>/`. Say the path in the reply |
| Reuse | One project, or many? Decides if stop 3 runs at all |
| Meaning in color | Do any colors carry meaning (status, category) or only look? Decide now, not later |
| Existing system | For an audit: the repo or folder |

## Step 2: Route

| Ask | Do | Load |
|---|---|---|
| "Pull the style from this site" | Extract, then package | `references/extract.md` → `references/package-templates.md` |
| No look given (even "make a design system for my bakery"), "show me options", or only a category, library brand, or style name | Show the menu in place of the Step 1 questions. Package the picks as a brief only if the user wants a system | `references/design-menu.md` → `references/extract.md` → `references/package-templates.md` |
| "Make a design system for X", and the brief describes a look | Create from brief, then package | `references/extract.md` → `references/package-templates.md` |
| "Turn it into code", tokens, Tailwind, component library | Package first, then code build | `references/code-build.md` + `assets/` |
| "Audit" or "harden" an existing system | Score it, fix the "no" rows | `references/audit-checklist.md` |
| Why does a rule exist? | Look up the bug | `references/bug-catalog.md` |

## Step 3: Steps

1. **Get evidence.** URL: Firecrawl scrape with the `branding` format first (colors, fonts, spacing), plus `html` for CSS variables. No Firecrawl: fetch the HTML and linked CSS and read `:root` variables, `@font-face`, and font links. Never invent an observed value. Brief: write the look in one concrete sentence (surface, ink, accent, rhythm).
2. **Map to tokens.** `surface`, `text`, `primary`, `secondary`, `success`, `warning`, `danger`, `neutral`, fonts (primary, display, mono), a 6-step type scale, weights, radius (`sm`, `md`), spacing scale. Mark anything not seen on the page as `(inferred)`.
3. **Check contrast by formula.** Text on every surface and button label on `primary` at 4.5:1 or more (WCAG 2.2 AA). Fix the token, do not eyeball it.
4. **Write the package.** Fill both templates in `references/package-templates.md`. Tailor Brand, Style Foundations, Writing Tone, and Do/Don't to this look. If the folder has an `index.json` registry, add the slug entry.
5. **Ship as code (only if reused).** Follow `references/code-build.md`: tokens from `DESIGN.md`, primitives, guard script, package, verify.
6. **Run the done check** below before you reply.

## Rules

1. **DESIGN.md front matter is the one source of truth for token values.** Every other copy (SKILL.md, tokens CSS, a showcase) must match it, and in code the guard script checks that.
2. **Observed or inferred, always labeled.** In URL mode, any value not on the page says `(inferred)` in DESIGN.md.
3. **Contrast is computed, never eyeballed**, against every surface the token can sit on.
4. **Rules are anchored.** Each Do/Don't names a token, number, or example. At least 2 are specific to this look, not boilerplate.
5. **A rule only in prose will be broken by accident, silently.** In code, every rule gets an automatic check (`references/code-build.md` section 4).
6. **Never delete a past decision.** Log changes newest first in `decisions.md`; mark old entries superseded with the reason.
7. **Typechecking is not verification.** Render it in a real browser at a narrow width before calling it done.

## Output

```
<slug>/
  SKILL.md       agent rules (TypeUI / awesome-design-skills format)
  DESIGN.md      YAML tokens + Overview, Style Foundations, Colors, Source & Provenance
  decisions.md   only when the system will evolve or ships as code
  tokens.css, tailwind-preset.cjs, check-tokens.mjs   only for stop 3
```

Reply with: links to the files, a token line (surface / text / primary / secondary hex, primary / display / mono font), and how to use it (copy `<slug>/` into `.claude/skills/`, or point design-funnel at `DESIGN.md`).

**Done when:**
- [ ] Every hex, font, and scale in SKILL.md matches DESIGN.md exactly
- [ ] Text on surface and label on primary pass 4.5:1
- [ ] Inferred values are labeled; source URL and date (or the brief) are in Source & Provenance
- [ ] Both files have valid YAML front matter
- [ ] At least 2 Do/Don't rules are specific to this look
- [ ] Stop 3 only: guard script runs, each check was broken once on purpose and failed, a component was rendered in a real consumer

## Pairs with

`research-brand` (add design: paste the DESIGN.md token line into its Design section) · `design-funnel` (builds pages from DESIGN.md or tokens CSS) · `gtm-campaign-brief` (optional Visual line) · `copy-asset` (words for the pages)
