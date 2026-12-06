# Code build (stop 3)

Load only when the system ships as code. Every rule here comes from a real bug that shipped silently: no error, no failed build, just wrong in the browser. The bug numbers point to `bug-catalog.md`.

Each section ends with one question: how is this enforced automatically? If the answer is "someone remembers", the section is not done.

## 1. Before you start

- **Reuse decides scope.** One project: sections 2 to 5 and 7. Many projects: all of it.
- Start from the packaged `DESIGN.md`. Its front matter is the source of truth; tokens CSS is derived from it.

## 2. Tokens

**2.1 Author each color once, as an RGB channel triplet.** Derive the rest. (Bug 1)
```css
--fire-rgb: 170 0 0;                       /* the only authored value */
--fire: rgb(var(--fire-rgb));              /* derived */
--fire-soft: rgb(var(--fire-rgb) / 0.18);  /* derived */
```
Tailwind opacity modifiers (`bg-fire/40`) cannot add alpha to an opaque `var(--x)` hex. The class resolves to nothing, with no warning.

**2.2 Every color that renders as text gets a `-text` variant**, and glyphs use it, never the base. (Bug 2)

**2.3 More than one surface tier means a measured elevation scale.** Compute the separation between tiers before building on it. One system shipped panels at 1.04:1 against the page and had to reverse its whole elevation model. Check every text-safe token against every tier it can sit on. (Bug 3)

**2.4 Motion: one easing curve, a small fixed set of durations.** If any JS animation (framer-motion, GSAP, `requestAnimationFrame`) uses them, export JS constants too. JS cannot see CSS variables, so hand-typed copies drift. (Bug 4)

**2.5 Glow and gradient caps are real numbers**, checked against the shipped value, including every gradient stop. "Subtle glow" with no ceiling grows back one component at a time.

**2.6 Each token gets a one-line comment on when to use it**, not just what it looks like.

## 3. Primitives

- Components use tokens only. No hex, no arbitrary values, no `white/10` literals. (Bug 5)
- Any `bg-x/10` class must target a token that can take alpha (2.1).
- **Variants are a lookup table keyed by the prop** (`Record<Variant, string>`), never a base class plus an expected override. Two classes at equal specificity on one element means source order picks the winner, silently. Same for state classes: either/or, never both. (Bugs 6, 19)
- **Clickable means a real `<a>` or `<button>`.** A styling prop that gives a `<div>` a pointer and hover lift gives keyboard users nothing. Ship a `CardLink`/`CardButton` twin. (Bug 7)
- **Lean on the platform for complex parts.** Native `<dialog>` gives focus trap and Escape for free. For tabs, verify roving tabindex: `[0,-1,-1,-1] → [-1,0,-1,-1]` on arrow keys.
- Custom icons get drawing rules up front (grid, stroke, caps), enforced like color rules.

## 4. Guard script

The highest-leverage file in the system. Adapt `assets/check-tokens.template.mjs`, ideally zero dependencies.

It must check:
- Every token a component or preset uses exists.
- DESIGN.md front matter values match tokens CSS.
- No hand-typed hex or literal opacity color in component source.
- Contrast for every text-safe token on every surface tier.
- Numeric caps on the shipped value, including the brightest gradient stop.
- JS motion constants match their CSS tokens.
- Structural rules that are easy to break, e.g. a glow utility never on a page-level element.

How it must run:
- **Against consumer code, not only its own repo** (`npx your-check ./src`). In one system every real violation happened in a consuming project the check never scanned. (Bug 8)
- **Scoped escape hatch:** `your-check-allow: <rule> (reason)` comments, never "turn the check off".
- **Scoped to code contexts** (class attributes, CSS values), not prose. A linter that flags its own docs gets disabled. (Bug 9)
- **Negative-test every check.** Break each rule once in a scratch copy and watch it fail. A check never seen failing is unverified.

## 5. Docs

- **`DESIGN.md`**: the why and the rules. Its rules map about 1:1 to what the guard enforces. A rule in one and not the other means one is missing.
- **`decisions.md`**: newest first. Never delete a superseded entry; mark it and say what changed and why.
- **No other doc that repeats values.** A second copy drifts.
- **A showcase renders the real tokens and components by importing the package.** A static page with inlined values fell two versions behind. If it must stay static for now, the guard checks its copy against the source. (Bug 20)
- **Deploy the showcase and view it at a narrow width.** An overflow bug that only shows at real widths survived three versions as a local file. (Bug 16)

## 6. Package and distribute

Only when reused across projects.

- **Ship an installable package** (`package.json` with an `exports` map). Never "copy these files": fixes cannot flow back upstream.
- **Tailwind presets do not merge `content`.** The consumer's array replaces the preset's. Export the globs, and every onboarding doc and scaffold must show `content: [...preset.content, ...yourGlobs]`. Verify with Tailwind's config resolution; an identical build after the "fix" means it did not work. (Bugs 10, 11)
- **Version with tags, not branches.** A branch pin moves under consumers silently. After a tag bump, force re-resolution (lockfiles pin the old commit) and confirm `node_modules` shows the new version.
- A scaffold or init command emits the correct spread-in config from day one.

## 7. Verify

Runs all the time, not once at the end.

- **Test from a fresh install or clone**, not the working directory, which hides missing exports and stale caches.
- **Diff the build output after a fix.** Unchanged output means the fix failed. (Bug 11)
- **Render it in a real consumer and look.** A font rendered in the wrong typeface and custom `animate-*` classes compiled to nothing; both passed every static check. (Bugs 12, 14)
- **Check convenient APIs with a cheap second method.** `document.fonts.check()` reports a font face, not a glyph; compare rendered width against a fallback instead. (Bug 13)
- **Timer and observer effects need a fail-open path.** `requestAnimationFrame` stops in background tabs; `IntersectionObserver` never fires on zero-area elements. Default to visible, and use explicit state (a flag, a counter) for anything that must be right. (Bugs 17, 18)
