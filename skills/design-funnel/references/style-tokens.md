# Style tokens

Turn whatever style input you have into the same small token set, then build with it.

## Token set

`bg`, `surface`, `border`, `text`, `textMuted`, `accent`, `accentLight`, `accentDim`, `fontHeading`, `fontBody`, `radius`.

## Sources, in priority order

| Input | How to read it |
|---|---|
| Design system (`design-system` tokens CSS / Tailwind preset, or a `design-skill-packager` DESIGN.md) | Use its tokens as is. Map names onto the set above. Do not add colors it lacks |
| Inspiration URL | `firecrawl_scrape` with `branding` and `screenshot` formats. Fallback: WebFetch the page and read CSS colors and fonts, or ask for a screenshot |
| Screenshot | Read colors, type style, spacing, and corner shape by eye. Name the hexes you pick |
| Plain description ("warm, calm, light, serif headlines") | Pick tokens that match. State your picks in the handoff |
| Nothing | Default below |

Copy the look, never the brand: no logos, product names, or images from an inspiration site.

## Default (dark zinc)

`bg #09090b`, `surface #18181b`, `border #27272a`, `text #fafafa`, `textMuted #a1a1aa`, `accent #6366f1`, system sans for both fonts, `radius 12px`.

## Deriving accent shades

| Token | Rule |
|---|---|
| `accentLight` | Accent lightened about 15% |
| `accentDim` | Accent at 12% opacity |
| `border` (when not given) | Accent at 15% opacity on dark themes; `rgba(0,0,0,0.08)` on light |

## Light themes

When the input is light, swap the base and keep the accent:

```css
--bg: #fafaf8; --surface: #f2f1ed; --border: rgba(0,0,0,0.08);
--text: #1a1a18; --text-muted: #6b6760;
```

Check body text on `bg` and button text on `accent` meet 4.5:1 contrast.

## Templates

When a template has its own CSS variables (for example `--gold` in `challenge-landing.jsx`), map the token set onto those variables. Leave the template's layout alone.
