---
name: gtm-brand-intel
description: "Builds a Brand Profile of a company or creator: their offer, niche, voice, and proof, from a website, YouTube channel, or LinkedIn URL. Use when researching a brand before writing copy, outreach, or a campaign brief; not for audience personas or messaging (use gtm-audience-intel) or visual style (use design-system)."
---

# Brand Intel

Reads a brand's public pages and writes one Brand Profile: what they sell, who they sell to, and how they sound. Every source ends in the same output, so the next skill always gets the same shape.

**Not for:** audience personas, pains, or messaging (use `gtm-audience-intel`), colors, fonts, and visual style (use `design-system`), campaign briefs (use `gtm-campaign-brief`), competitor or market research.

## Step 1: Intake

Ask only for what is missing.

| Input | Why |
|---|---|
| URL | Required. Website, YouTube channel, LinkedIn page, or any public profile |
| Brand name | Optional. Helps when the name is common or the page is thin |
| Extra sources | Optional. A second URL, sales page, or pasted copy makes voice and offer stronger |
| Design layer | Optional. Say "add design" to also run `design-system` on the same site |

## Step 2: Route

| Source | Load |
|---|---|
| Website (any URL not below) | `references/sources.md` → Website |
| YouTube (`youtube.com/@…`, `/c/…`, `/channel/…`, `youtu.be/…`) | `references/sources.md` → YouTube |
| LinkedIn (`linkedin.com/company/…` or `/in/…`) | `references/sources.md` → LinkedIn |
| Anything else (Instagram, X, Substack, podcast) | `references/sources.md` → Other |
| Rating the voice | `references/voice-dimensions.md` |
| Picking the archetype | `references/brand-archetypes.md` |
| Writing the output | `references/brand-profile-template.md` |

## Step 3: Steps

1. **Fetch.** Pull the pages listed for that source. If the text is thin (under ~500 words), add web search as `sources.md` says.
2. **Offer.** Name what they sell, the price hint, the named method (if any), and the main call to action.
3. **Niche.** Name the market, who they serve in their own words, and how they claim to be different.
4. **Voice.** Rate the 5 dials, write do's and don'ts, and copy 3 real lines word for word. Assign one archetype.
5. **Proof.** List the numbers, clients, press, and testimonials you can see.
6. **Gaps.** List what you could not find and what you had to guess.
7. **Handoff.** Fill the handoff block so `gtm-audience-intel` and `gtm-campaign-brief` can read it.
8. **Design (only if asked).** Run `design-system` on the same site and add its summary under "Design".

## Rules

1. **Real quotes only.** Voice samples are copied lines, never summaries. Mark anything you wrote yourself `(inferred)`.
2. **No made-up facts.** No guessed prices, client names, or numbers. Write `not stated` instead.
3. **Same shape every time.** Keep every section. If a field does not apply, write `N/A: <reason>`.
4. **Their words first.** Describe the niche and the buyer the way the brand does, then add your plain read.
5. **Brand side only.** No personas, fears, or competitor analysis. Hand those off.
6. **Stop when the source is empty.** A 404, a placeholder, a login wall, or under 200 words after search gives `INSUFFICIENT_DATA`. Say why and ask for another URL.

## Output

One Markdown document built from `references/brand-profile-template.md`:

```
# <Brand> Brand Profile
> Source · Type · Quality · Inferred fields · Date
## 1. Offer
## 2. Niche
## 3. Voice
## 4. Proof
## 5. Gaps
## 6. Handoff
## Design (optional)
```

**Quality flag.** `PASS` means offer and niche are clear, there are 3 real voice lines, and 2 or more proof points. `THIN_DATA` means some fields are guesses (list them). `INSUFFICIENT_DATA` means stop (see rule 6).

**Done when:** every section is filled or marked `N/A`, the quality flag is set, and the handoff block is complete.

## Pairs with

`gtm-audience-intel` (ICP and messaging, reads this profile) · `gtm-campaign-brief` (campaign brief, reads this profile and the audience report) · `design-system` (optional visual layer) · `gtm-cold-email` and `copy-funnel` (use the voice section)
