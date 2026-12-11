# Quality Checklist

Run the section that matches the asset before delivering.

## Offer
- [ ] Named audience, not "people"
- [ ] 5 distinct mistakes; fixing one does not fix another
- [ ] 3 costs in the subtitle; at least 2 have a number or time frame
- [ ] Every number in a cost came from the user; otherwise it is `[NEED: cost figure]` and listed as a placeholder
- [ ] Anchor noun in the name; no word repeated between name and subtitle
- [ ] Ends with the fix promise
- [ ] Passes the read-aloud test

## EEC
- [ ] Day 0 plus 5 lesson days; Day 0 lists all 5 topics
- [ ] Each lesson has all 5 parts; Days 1 to 4 tease the next day; Day 5 wraps up
- [ ] Every prose block follows 1-3-1
- [ ] 3 to 5 bullets per section; each bullet 1 to 3 sentences with one real detail
- [ ] Under 1,000 words; same subject pattern each day
- [ ] Max one PS per email, pressure rising Day 1 → 5, all PS links to one offer
- [ ] No PS story, deadline, or guarantee the user did not give
- [ ] `python3 scripts/eec_tools.py validate` passes

## Sequences
- [ ] Right sequence for the offer (book-a-call only for call-based offers)
- [ ] Correct CTA target (pre-launch → waitlist, launch → checkout)
- [ ] Every required email present, or dropped on purpose with a note
- [ ] Reply prompts and link counts kept where the playbook asks
- [ ] Launch emails each have a PS
- [ ] Every email has Subject, Preview, and send timing
- [ ] Welcome: Email 1 PS reply bonus (if any) and Email 3 reply ask kept; Email 4 left long
- [ ] Abandoned cart Email 1: subject, preview, or first line names the result they were buying
- [ ] Abandoned cart and launch: price-rise, deadline, and scarcity lines only if the user confirmed them true

## Pages
- [ ] One goal and one CTA target per page
- [ ] Headline names the audience and the outcome
- [ ] Bullets are benefits, not a table of contents
- [ ] Trust line, proof, and guarantee blocks appear only with real material; otherwise dropped and noted
- [ ] Sales page answers every buyer question in `pages.md`

## Every asset
- [ ] Nothing invented: proof, counts, deadlines, guarantees, stories are the user's
- [ ] Reader feelings and circumstances are questions or conditionals, never stated as fact; no "I hope this helps" closers
- [ ] Customer feelings and results appear only if the user's proof input contains them word for word; otherwise `[NEED: testimonial]`. A count never proves a feeling ("312 joined, and many felt unready" fails)
- [ ] "You" voice, short sentences, active verbs, no hype words or hedging
- [ ] Zero em dashes; no staged run-ups
- [ ] No fake contrast in any form. Any two-clause setup and correction is a contrast: state only the true side. Search the draft for ", not ", "sounds right", "says nothing about", "tells you nothing", "looks like", "You think", "gets you nothing", and "rather ... than", and rewrite each hit as one direct statement
- [ ] No run-ups or sayings: search for "Picture the", "Here is the", "Here's something I learned", "one ... at a time", and "Each ... is ..., and each one" and cut each hit
- [ ] `python3 scripts/eec_tools.py validate --copy <file>` passes on every email or page (catches dashes, hype, hedges, and banned run-ups)
- [ ] No "no perfect time / week / moment" lines; name one concrete cost of waiting from the brief instead
- [ ] No prevalence claims ("many", "everywhere", "most owners") without an example or source in the same sentence
- [ ] No unbacked superlatives ("most common", "more than anything else") unless the user gave the data
- [ ] Swap test: the headline, offer name, or each lesson fix names the paid method, sender, or a brief fact; a competitor could not reuse it unchanged
- [ ] Stories use only the user's facts: every story sentence maps to a fact in the brief (no added times, frequencies, or aftermath)
- [ ] Same "I"/"we" throughout
- [ ] All links, images, and missing facts are labelled placeholders (`[LINK]`, `{IMAGE}`, `[NEED: ...]`), listed at the end
- [ ] Output ends with the Placeholders list and the Dropped or changed list
- [ ] Readable on a phone in 30 seconds (welcome Email 4 and sales pages are long on purpose: scannable, not short)

## After sending (tell the user what to watch)
| Signal | Healthy | Fix if not |
|---|---|---|
| Open rate | 40%+ for a fresh EEC | Subject lines, sender name, send time |
| Unsubscribes | Under 2% per email | Promise and content do not match |
| Drop after Day 1 | Small | Day 1 did not deliver the offer promise |
| Replies | Some every send | Asks are too vague, or tone is off |
| Offer clicks, no sales | n/a | Sales page or price, not the emails |
