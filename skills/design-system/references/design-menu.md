# Design menu

Load when the user gives no look, asks for options, or names only a category, a brand, or a style. Three picks, any of them can be skipped.

| Pick | Answers | Decides | Where |
|---|---|---|---|
| Category | What kind of business? | Nothing on the page. It shortens the brand list | `category` column in `awesome-design-md/INDEX.md` |
| Brand design | Whose look? | Colors, fonts, corner radius, contrast pairs | `awesome-design-md/INDEX.md` |
| Design style | What layout and feel? | Grid, card and border framing, density, surface feel | `awesome-design-skills/INDEX.md` |

## Show the menu (one message)

1. Read both `INDEX.md` files. Open no `DESIGN.md` yet.
2. Guess the category from the offer and say it. If the user asks to see all categories, all styles, or every brand in a category, list them from the index.
3. Show 3 brand designs that fit (name, mood, colors, one line on why). Look in the category first, then outside it when a better fit is there.
4. Show 3 design styles that fit (name, look, one line on why).
5. Recommend one pair, then wait. Nobody can answer: take that pair and say why in the handoff.

**One pick already made:** keep it, offer the missing pick once, and wait.

- Style named: show 3 brands for it.
- Library brand named: show 3 styles for it.
- Category named: show 3 brands from it and 3 styles.
- The user gave their own brand or design system: that is the brand pick. Show styles only when they ask for options.

If they skip the missing pick, or nobody can answer, use "Style only" or "Brand only" below. If the user is only browsing, stop after the list. Build or package nothing.

## Combine the picks

- **Brand and style:** brand wins on colors, fonts, corner radius, and contrast. Style wins on grid, framing, density, and surface feel. Ignore the style file's hexes and fonts.
- **Brand only (style pick skipped):** use its `DESIGN.md` as the design system. It decides all of the above: colors, fonts, corner radius, contrast, grid, framing, density, and surface feel. In a funnel, the brand keeps colors, fonts, corner radius, and contrast, and `design-funnel` wins on the rest: `design-rules.md` on framing, space, and its banned effects (a brand's gradient or glow is dropped), `layouts.md` on page shape.
- **Style only (brand pick skipped):** take grid, framing, density, and surface feel from the style. Choose colors, fonts, and corner radius from the look line and the offer's own world, not from the style file's samples. Check text on every surface and the button label at 4.5:1.

Read only the chosen `DESIGN.md` files. Copy the look, never logos, names, or brand marks.
