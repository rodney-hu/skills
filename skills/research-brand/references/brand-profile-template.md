# Brand Profile Template

Fill every section. If a field does not apply, write `N/A: <reason>`. If you guessed, add `(inferred)`.

---

```
# <Brand Name> Brand Profile

> Source: <url> · Type: website | youtube | linkedin | other
> Quality: PASS | THIN_DATA
> Inferred fields: <list, or "none">
> Date: <YYYY-MM-DD>

**In one line:** <What they do, for whom, in plain words.>
```

---

## 1. Offer

| Field | Detail |
|---|---|
| **Core offer** | What they sell, teach, or promote, in 1 to 2 sentences |
| **Offer type** | Product / service / course / community / coaching / software / other |
| **Promise** | The result they say the buyer gets |
| **Price signal** | Exact price, range, tier names, or `not stated` |
| **Named method** | Their branded system or framework. Mark `(stated)`, `(inferred)`, or `(none)` |
| **Method steps** | 2 to 5 steps if the method has them, else `N/A` |
| **Main CTA** | The one action they push most: book, buy, apply, subscribe, download |
| **CTA wording** | Their exact button or link text |
| **Friction** | Low (free, instant) / Medium (paid, low price) / High (call, application) |
| **Other ways in** | Lead magnets, free trials, newsletter, webinars |

## 2. Niche

| Field | Detail |
|---|---|
| **Market** | Specific category, e.g. "B2B SaaS positioning for technical founders" |
| **Who they serve (their words)** | Copied or close to copied from the site |
| **Who they serve (plain read)** | Your short read: role, size, stage |
| **Positioning** | How they claim to be different, in one sentence |
| **Differentiators** | 2 to 3 bullets |
| **Themes** | 3 to 5 topics they return to again and again |
| **Owned channels** | Site, newsletter, podcast, YouTube, community, with URLs |

## 3. Voice

| Dial | Rating | Why |
|---|---|---|
| **Formality** | Casual / Approachable / Professional | |
| **Complexity** | Simple / Moderate / Technical | |
| **Energy** | Reserved / Balanced / Energetic | |
| **Point of view** | We-focused / Balanced / You-focused | |
| **Sentence length** | Short / Medium / Long | |

**Archetype:** <Primary> (× <Secondary>, if split). <One sentence on why.>

**Do:**
- <Specific habit, e.g. "Opens with the result, not the process">
- <…>

**Don't:**
- <Specific habit, e.g. "Never uses corporate jargon">
- <…>

**Words they use:** <5 to 10 signature words or phrases>

**Words they avoid:** <words that would sound off-brand, if clear>

**Real lines (copied, not summarized):**
> "<line 1>"
>
> "<line 2>"
>
> "<line 3>"

## 4. Proof

| Type | What you saw |
|---|---|
| **Numbers** | Customers, followers, revenue, results |
| **Named clients or logos** | |
| **Testimonials** | Short quote + who said it |
| **Press or awards** | |
| **Founder credentials** | Years in market, past roles |

## 5. Relevance

This section shows we did the work. Each observation must be specific to this brand and have a source.

**What we noticed (3):**
1. <Specific thing: a line, launch, page, number, or habit> ([source](<url>))
2. <…> ([source](<url>))
3. <…> ([source](<url>))

**Where we fit (1 to 3):**
- <Opening> because <observation or gap it comes from>.

If the user gave no angle, write openings tied to the brand's own goals (e.g. "Their main CTA is a call, but there is no lead magnet to warm cold visitors.").

## 6. Gaps

- **Not found:** <what you looked for and could not see>
- **Guessed:** <fields you inferred and why>
- **Weak spots seen:** <e.g. "no testimonials", "offer is unclear above the fold">

## Handoff file

Write `<slug>-brand.json` from `output-template.json` and run `scripts/validate.py` on it. Copy values from the sections above. Do not add new facts there. Keep every key; use `"none found"` or `[]` when empty.

## Design (optional)

Only when the user asked for the design layer. Paste the token line from `design-system` (surface, text, primary, secondary, fonts, style words) and link its `DESIGN.md`. Firecrawl's `branding` scrape format is a quick way to pull colors and fonts. Otherwise write `Not run.`
