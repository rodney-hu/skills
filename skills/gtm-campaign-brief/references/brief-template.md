# Brief Template, Key Map, and Definition of Done

## Key map: where each field comes from

| Brief field | research-brand Handoff key | research-audience JSON key |
|---|---|---|
| Brand, one line | brand_name, url, one_line | |
| Niche, positioning | niche, who_they_serve, positioning | |
| Offer | core_offer, price_signal, cta_pattern | |
| Mechanism | core_mechanism | |
| Voice | brand_voice, voice_do, voice_dont, voice_samples | messaging.words_use, words_avoid |
| Proof | proof_signals | messaging.proof_points (real only) |
| ICP | | icp.in_their_words, icp.b2b or icp.b2c, target_archetype, audience_identity_trigger |
| Problem | | audience_problem, pains[].pain |
| Cost of inaction | | pains[].cost_of_inaction, messaging.cost_of_inaction |
| Desires / fears | | audience_desires, audience_fears |
| Their words | | activation_language[].quote (3+ verbatim, with source) |
| Transformation | | transformation_statement ("From X to Y") |
| Core insight | | core_insight |
| Angle options | | messaging.angles (pain, desire, identity) |
| Positioning, promise | | messaging.positioning, core_promise |
| Hooks | | messaging.hooks |
| Objections | | messaging.objections |
| CTA options | cta_pattern (current) | messaging.cta_options |
| Gaps | Gaps section, quality | |
| Visual | Design section (optional) | |

Optional `research-competitor` JSON keys:

| Brief field | research-competitor JSON key |
|---|---|
| Competitor angle | differentiation_angles (pick one), market_gaps |
| Concept ideas to model | winning_campaigns (strong or medium only), best_practices |
| Quick wins | low_hanging_fruit |
| Gaps and risks | market_gaps, quality_notes |

Read the brand Handoff block and the audience JSON first; fall back to the report text. If a key is missing, map by meaning and note the mismatch under Open questions.

## Output 1: Campaign brief

```
# Campaign Brief: {brand} | {campaign name}
Mode: Client | Prospect    Date: {date}

## 1. Snapshot
{brand} sells {offer} to {target_archetype} in {niche}. Biggest gap: {gap}.

## 2. Goal and KPI
Goal: {one goal}    KPI: {metric + target}    Window: {weeks}

## 3. Audience
Who: {icp}
Problem: {audience_problem}    Cost of waiting: {cost_of_inaction}
Wants: {desires}    Fears: {fears}
Their words: "{quote 1}" · "{quote 2}" · "{quote 3}"

## 4. Offer
{offer name, price, guarantee}    Entry point: {free or low-cost first step}

## 5. Core message
Big idea: {one line}
Angle: {pain | desire | identity} because {reason}
Promise: {transformation_statement}
Mechanism: {named method or INFERRED}
Proof: {real proof points or "gap: none yet"}

## 6. Campaign concept
Hero asset: {e.g. 5-day email course, challenge, webinar, quiz}
Arc: {step 1} > {step 2} > {step 3} > {step 4} > {offer}

## 7. Channels and assets
| Asset | Job | Channel | Made with |
|---|---|---|---|
| {asset} | {job} | {channel} | {skill} |

## 8. Timeline
Week 1: ... Week 2: ... Launch: ...

## 9. Visual (only with a design system)
{palette, type, components to reuse}

## 10. Competitor angle
{angle} fills {gap}, vs {rivals}. Model: {winning campaign or best practice}.
Or, without research-competitor: "Not researched. Run research-competitor."

## 11. Gaps and risks
- {missing proof, unclear offer, channel risk}

## 12. Open questions
- {what the client must answer before build}
```

## Output 2: JSON handoff

```json
{
  "brand": "",
  "mode": "client | prospect",
  "goal": { "type": "leads | sales | signups | calls | reactivation", "kpi": "", "window_weeks": 0 },
  "gap": { "category": "", "evidence": "" },
  "audience": {
    "target_archetype": "",
    "audience_problem": "",
    "cost_of_inaction": "",
    "audience_desires": [],
    "audience_fears": [],
    "activation_language": [],
    "transformation_statement": ""
  },
  "offer": { "name": "", "price": "", "entry_point": "" },
  "message": { "big_idea": "", "angle": "pain | desire | identity", "mechanism": "", "proof_points": [], "cta": "" },
  "concept": { "hero_asset": "", "arc": [] },
  "assets": [ { "name": "", "job": "", "channel": "", "skill": "" } ],
  "competitor_angle": { "angle": "", "gap": "", "rivals": [], "model_on": "" },
  "open_questions": [],
  "confidence": { "field_name": "HIGH | MEDIUM | INFERRED" }
}
```

`copy-funnel` reads `audience`, `offer`, `message`, `concept`. `design-funnel` reads `goal`, `offer`, `concept`, the `assets` rows where `skill` is `design-funnel`, and the design system for style. `gtm-cold-email` reads `gap`, `audience.target_archetype`, `audience.audience_problem`, and `concept.hero_asset`.

## Definition of done

- Every section filled, or marked as a gap with what is missing.
- One goal, one angle, one CTA.
- At least 3 verbatim audience quotes, desires and fears mirror each other, transformation reads "From X to Y".
- Every proof point traces to an input. No invented numbers.
- Every asset names the skill that makes it.
- Competitor angle comes from research-competitor JSON or says "Not researched". (`competitor_angle` is `null` when not researched.)
- JSON is valid and matches the brief.
