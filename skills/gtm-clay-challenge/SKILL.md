---
name: gtm-clay-challenge
description: "Generates a Clay Cup-style GTM practice challenge: a 1-page business brief with a self-score rubric, or a 30-question timed data drill, plus hints and checks on request. Use for Clay or GTM-engineering practice, drills, or hints; not for real prospecting or outreach (use gtm-campaign-brief or gtm-cold-email)."
---

# Clay Cup-Style Challenge

Makes a fresh, realistic GTM practice problem in the Clay Cup format: one scenario, one objective, a hard time box, fixed deliverables, and a rubric. Same reps every time (ICP, signals, scored list, a message that is not generic), new material each time. Built for Clay, works with any enrichment or automation tool.

**Not for:** real prospecting or campaigns (use `gtm-campaign-brief`), sending real outreach (use `gtm-cold-email`), researching a real company for sales (use `research-brand`).

## Step 1: Intake (one short message)

Ask only for what is missing. If the request already answers it ("hiring-themed data race", "lead-gen challenge for notion.so"), skip the question.

| Input | Options | Default |
|---|---|---|
| Format | **Brief** (scenario + 4 deliverables, 20 to 30 min build) or **Data race** (30 tiered numeric questions, 20 min sprint) | Ask |
| Subject | Fictional company, or a real company (name or URL) | Fictional |
| Category (brief only) | Lead-gen, Hiring, Market research, Event ops | Rotate away from the last one used |
| Time box | 20 min (warm build) or 30 min (first try at a new category) | Say which, user can change |
| Build tool | Clay, or the user's own stack (Apollo, n8n, Make, sheets + AI, etc.) | Clay |

## Step 2: Route

| Need | Load |
|---|---|
| Brief template, the 4 categories, how to pick one, model solution template | `references/scenario-categories.md` |
| Data race template and question design rules | `references/data-race-question-bank.md` |

## Step 3: Steps

1. **Real company? Research it first.** Use any web search or fetch tool you have. If you have none, ask the user to paste a few facts (what they do, stage, funding, hiring, competitors). Use real facts for the setup. Invent only what the exercise needs (like an internal goal) and mark it as invented. If no category was given, pick the one that fits what you found and say why in one line.
2. **Write the challenge** from the matching template.
3. **Attach the rubric** (below) to every brief. For a data race, use the drill score instead.
4. **Deliver** as one Markdown document the user keeps open while building. Crisp, a little high-stakes, no notes on how it was made. Name one specific next lever (another category, or the same scenario as a data race). Say a check is available once they have built something.
5. **Hold the check until asked.** Prepare nothing up front. When they ask:
   - **Nudge** (stuck mid-build on one piece): one pointed hint. For a drill question, name the type of lookup or tool step that answers it, never the number.
   - **Full reveal** (done, or wants everything): for a brief, write the model solution from the template, framed as one strong approach, not the answer. For a drill, look up the real answers then (all 30, or only the ones they flag) and give feedback by question number, not a raw list.

### Self-score rubric (briefs)

> **Self-score each build, 1 to 5 on:**
> - **Problem framing:** did you nail the *ideal* profile, not just "a good" one?
> - **Logical structure:** clear ICP → validation signals → scored list → output, in that order?
> - **Effective use of tool primitives:** enrichment waterfalls, AI columns or agents, formulas chosen on purpose, not thrown at the prompt?
> - **Execution speed:** visible progress inside the time box, not stalled on setup?
> - **Ability to explain decisions:** could you defend every column to a judge who knows where it will break?
> - **Personalization standout:** would the final message be clearly non-generic to the recipient?

### Drill score (data race)

Raw score out of 6000 (10 × 100 + 10 × 200 + 10 × 300), plus a note on which tier slowed them down most.

## Rules

1. **One page.** A sprawling brief is a spec, not a challenge. Cut it back.
2. **One objective.** Never a bundle of goals.
3. **Always a stated time box.**
4. **Build-only constraint by default:** build in the chosen tool from a blank table, no pre-built templates or AI-builder shortcuts. Relax only if the user asks for an easier on-ramp.
5. **Never pre-solve a data race.** The workflow is the exercise. Look up answers only when asked to check.
6. **Real company = practice only.** Say so in the brief. Any message is for skill-building and is never sent. Never imply contacting real people.
7. **Checks stay hidden** until the user asks for a nudge or a reveal. Never in the same reply as the challenge.
8. **Harder or easier drill:** change the tier mix (more hards), not the point values.

## Output

One Markdown challenge doc: title, scenario, objective, time box + constraint, deliverables (or 30 questions), rubric (or scoring line), practice-only note if the company is real.

**Done when:** it fits on one page, has one objective, a time box, the build-only line, and the rubric or drill score; real-company facts are marked real vs. invented; no answers or model solution are included.

## Pairs with

- `research-brand`: deeper grounding when the practice company is real.
- `research-competitor`: real rivals for a market-research brief or a themed data race.
- `gtm-campaign-brief` and `gtm-cold-email`: when practice turns into a real campaign.
