---
name: gtm-campaign-brief
description: "Builds a one-page campaign brief for a company (goal, audience, offer, core message, campaign concept, channels, asset list, timeline) from a research-brand Brand Profile and a research-audience JSON file, plus research-competitor JSON when available. Use when planning a campaign for a client or prospect; not for researching the brand (use research-brand), the audience (use research-audience), or writing the assets (use copy-funnel)."
---

# Campaign Brief

Turns brand intel and audience intel into one campaign brief a team can build from. It plans the campaign. Other skills research the inputs and write the assets.

**Not for:** researching a brand from scratch (use `research-brand`), building personas (use `research-audience`), writing pages or emails (use `copy-funnel`), cold outreach (use `gtm-cold-email`), pricing the offer (use `copy-offer`).

## Step 1: Intake

Ask only for what is missing. Never invent facts.

| Input | Source | Required |
|---|---|---|
| Brand Profile: offer, niche, voice, proof | `research-brand` | Yes |
| Audience JSON (`<brand>-audience.json`): ICP, pains with cost of inaction, desires/fears, voice of customer, messaging | `research-audience` | Yes |
| Campaign goal | User: leads, sales, signups, calls, or reactivation | Yes (default: leads) |
| Constraints | User: budget, timeline, channels on/off, who builds | No |
| Design system | `design-system` or `design-skill-packager` | No: adds a Visual line |
| Competitor JSON (`<brand>-competitors.json`): gaps, angles, proven campaigns, quick wins | `research-competitor` | No: fills the Competitor angle, see Rules |
| Mode | Client (we run it) or Prospect (we pitch it) | No (default: Client) |

## Step 2: Route

| You have | Do |
|---|---|
| Brand Profile + audience JSON | Go to Step 3 |
| Only a URL | Run `research-brand`, then `research-audience`, then Step 3 |
| Brand Profile only | Run `research-audience` on it, then Step 3 |
| Audience JSON only | Run `research-brand` on the same URL, then Step 3 |

## Step 3: Build the brief

1. **Map inputs.** Pull fields into the brief using the key map in `references/brief-template.md`. Keep each field's confidence label from its source.
2. **Gap check.** Score the brand's funnel with `references/gap-signals.md`. The biggest gap picks the campaign type. If the funnel is complete, say so and pick a growth play instead (new offer, new channel, reactivation).
3. **Pick the angle.** Choose one angle from the messaging kit (pain, desire, or identity) that fits the goal and the gap. With competitor JSON, prefer the angle that fills a market gap. Say why in one line.
4. **Design the concept.** One big idea, one hero asset, and a short arc (for example a 5-day email course: problem, reframe, mechanism, proof, offer).
5. **List the assets.** Each asset gets a name, purpose, channel, and the skill that makes it.
6. **Fill the template** in `references/brief-template.md`, then the JSON handoff.
7. **Check** against the Definition of Done in the template.

## Rules

1. **One goal, one angle, one CTA.** A brief that tries to do three things does none.
2. **Use their words.** Headlines and hooks come from verbatim audience language, not ours.
3. **No made-up proof.** Only real numbers, clients, and quotes from the inputs. Missing proof is a gap, not a guess.
4. **Label every inference.** Anything not in the inputs is marked `INFERRED`.
5. **Competitor slot stays honest.** With `research-competitor` JSON, fill it from `differentiation_angles`, `market_gaps`, and `winning_campaigns`. Without it, write `Competitor angle: not researched` and suggest running `research-competitor`. Never invent competitors.
6. **Plan, don't write.** Name the assets and their job. Leave the copy to the skills listed.
7. **One page.** The brief fits on one screen. Detail lives in the JSON and the source files.

## Output

1. **Campaign brief** (Markdown, sections in template order).
2. **JSON handoff** for `copy-funnel`, `design-funnel`, and `gtm-cold-email`.
3. **Open questions** the client must answer before build.

Done when every template section is filled or marked as a gap, every asset has an owner skill, and the JSON validates.

## Pairs with

`research-brand` + `research-audience` (inputs) · `research-competitor` (optional input: gaps and angles) · `copy-offer` (shape the offer first) · `copy-funnel` (write the assets) · `design-funnel` (build the pages) · `gtm-cold-email` (pitch it in Prospect mode)
