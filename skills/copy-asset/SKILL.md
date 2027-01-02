---
name: copy-asset
description: "Writes 1-to-many owned conversion assets: lead magnet offers, 5-day email courses, landing/website/opt-in/bridge/VSL/thank-you/sales pages, newsletters, and email sequences (welcome, abandoned cart, book-a-call, pre-launch, launch, broadcast, nurture). Use when writing owned web pages, funnels, lead magnets, email courses, newsletters, or lifecycle/launch emails; not for public social content (use copy-social), 1-to-1 outreach (use copy-outreach), offer pricing (use copy-offer), or editing drafts (use copy-edit)."
---

# Asset Copy

Writes 1-to-many owned conversion assets: the free offer, landing and website pages, newsletters, and every email from sign-up to sale. One intake, then load **only** the playbook for the asset requested.

**Not for:** public social posts, hooks, or threads (use `copy-social`), 1-to-1 cold or warm outreach (use `copy-outreach`), pricing or packaging the paid offer (use `copy-offer`), editing an existing draft (use `copy-edit`).

## Step 1: Intake (one message)

Ask only for what is missing, in one message. Never invent facts.

If the user wants the draft now, or does not answer, write it anyway: put `[NEED: what is missing]` where a fact belongs, or drop that part, and list every `[NEED]` at the end. Never fill a gap with a plausible guess.

| Input | Why |
|---|---|
| Audience | One named group ("freelance video editors"), never "people" |
| Topic + outcome | What they learn and the concrete result they get |
| Asset | Which row of the router below |
| Paid offer | Name, price, link, guarantee, bonuses (or "none yet") |
| Proof | Real numbers, customer count, testimonials (or "none") |
| Sender | Name, and "I" or "we" (pick once, keep it in every email) |
| Voice sample | 1 to 3 past emails or posts. Match tone only, not structure |

If the user gives a brand voice guide or a voice skill, apply it to tone. Structure always comes from the playbook.

## Step 2: Route

| Asset | Load |
|---|---|
| Free offer / lead magnet name and promise | `references/lead-magnet-offer.md` |
| 5-day email course (EEC) + welcome email + PS selling | `references/eec.md` (needs the offer first) |
| Opt-in, bridge/VSL, thank-you, sales, or website page | `references/pages.md` |
| New subscriber welcome (4 emails) | `references/sequences/welcome.md` |
| Checkout drop-off (4 emails) | `references/sequences/abandoned-cart.md` |
| Lead applied but did not book a call, $1k+ offers (5 emails) | `references/sequences/book-a-call.md` |
| Waitlist warm-up before launch (up to 10 emails) | `references/sequences/pre-launch.md` |
| Cart-open sales window (up to 10 emails) | `references/sequences/launch.md` |
| Newsletter, one-off broadcast, or nurture series | `references/sequences/broadcast-nurture.md` |
| Worked examples (fictional brand) | `references/examples.md` |
| Final quality check | `references/checklist.md` |

Common chains: offer → EEC → opt-in page → thank-you page. Pre-launch → launch → abandoned cart.

## Rules for every asset

1. **Concrete beats vague.** Write "loses 6 hours a week to revisions" in place of "wastes time". Numbers, scenes, money, days.
2. **One CTA per asset.** One link target. It can repeat, but it never splits. A reply ask is not a second CTA. The only other links allowed are the ones a playbook names as content, not CTAs (welcome Email 2 resources, the bridge page "no thanks" link, the abandoned cart testimonials link).
3. **Name the reader.** Use their words for their problem and goal.
4. **No made-up proof.** No fake testimonials, customer counts, price rises, deadlines, or scarcity. State a customer feeling or result only if the user's proof input contains it word for word; otherwise `[NEED: testimonial]`. If a section needs proof the user lacks, drop or reshape the section and say so.
5. **Plain words, no AI tells.** Short sentences, active voice, "you". No em dashes: use a period, comma, colon, or parentheses. No hype or filler words: leverage, unlock, unleash, elevate, empower, seamless, robust, game-changer, journey, delve, transform, supercharge, "in today's world". No fake contrast in any form: "it's not X, it's Y", "X, not Y" tails, "Not A, not B, but C", "You are not X. You are Y.", or "It sounds right. It isn't." State the point directly. No staged run-ups ("here's the thing", "the real X is this:", "Here is the cost of waiting:", "Here's something I learned", "Picture the scene"), no empty sayings ("Start, and the next step gets clear", "one Sunday at a time"), no hedges (maybe, might, sort of), no unbacked superlatives ("most common", "more than anything else") unless the user gave the data.
6. **Emails stay under ~1,000 words** unless the playbook says a long story email (welcome Email 4). Pages match reader temperature: cold traffic gets shorter copy.
7. **Placeholders, not guesses.** Links as `[CHECKOUT LINK]`, images as `{IMAGE: what it shows}`, missing facts as `[NEED: ...]`.
8. **Gaps go to the user, never the reader.** Do not write "I don't have stories yet" or "resources coming soon" into the copy. Use another angle, a `[NEED: ...]`, or drop the part, and explain it in the Dropped or changed list.
9. **Whole sequence in one pass.** Deliver every email of a sequence together unless asked for one at a time.
10. **Make it theirs.** Name the paid method, the sender, or one fact from the brief in each headline, offer name, or lesson fix, so a competitor could not reuse the copy unchanged.

## Output format

For each email:

```
## Email N: <working name>
Subject: ...
Preview: ...
---
<body>
```

Send timing goes under the working name for sequences (`When: 1 hour after checkout left`).

Pages: section headers in order, copy under each.

End every asset with:
- **Placeholders:** every `[LINK]`, `{IMAGE}`, and `[NEED: ...]`, one per line.
- **Dropped or changed:** any section or email you skipped or reshaped because a fact was missing or untrue, and why. Say "none" if none.

## Tools

`scripts/eec_tools.py` (Python 3, no dependencies):
- `offer` builds the offer title from audience, topic, 3 outcomes, and an anchor noun.
- `validate --copy <file>` checks any email or page for dashes, hype words, hedges, and banned run-ups and sayings. Run it on every asset.
- `validate` checks an EEC offer JSON and email files against the checklist rules (structure, bullets, PS count, link targets, em dashes, hype and hedge words). Run it on every EEC before delivering and fix each FIX line.
- `package` turns approved emails into Markdown, CSV (for email platforms), and JSON.

Run `python3 scripts/eec_tools.py <command> --help` for flags.

**Done when:** every rule above passes, `references/checklist.md` passes, one CTA target is used, no proof is invented, `validate` passes for an EEC, and the Placeholders and Dropped lists close the output.

## Pairs with

`copy-offer` (build the paid offer first) · `design-funnel` (render pages from this copy) · `copy-edit` (final polish)
