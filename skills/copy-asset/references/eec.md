# 5-Day Email Course (EEC)

An educational email course delivers the lead magnet: one welcome email, then one lesson a day for 5 days. Build the offer first (`lead-magnet-offer.md`). Each day covers one mistake (or skill, step, template).

## Send plan

| Email | Timing | Job |
|---|---|---|
| Day 0 welcome | Right after sign-up | Confirm, set expectations, list all 5 topics |
| Days 1 to 4 | +1 day each | One lesson, tease the next |
| Day 5 | +1 day | Last lesson, wrap up, strongest offer push (if any) |

Subject pattern: `[Course name], Day N: [lesson title]`. Keep it the same shape every day so readers spot it.

## Day 0 welcome

1. Thank them and name the course.
2. Say what arrives and when ("one short lesson each morning for 5 days").
3. List the 5 lessons as bullets.
4. One small ask that trains replies: "Reply with your biggest question about [topic]."
5. No pitch in the body. If there is a paid offer, a one-line PS mention is fine; save the push for the lessons.

## Lesson email: 5 parts

1. **Recap and promise.** Day number, today's mistake, and 3 bullets: why it happens, what it costs, how to fix it.
2. **The mistake.** Prose block, then 3 to 5 bullets on what it costs.
3. **Why it happens.** Prose block, then 3 to 5 bullets on the causes (beliefs, bad advice, missing info).
4. **The fix.** Prose block, then 3 to 5 bullets with concrete actions.
5. **Tomorrow.** Short recap, then tease tomorrow's mistake. On Day 5, replace with a send-off and the final offer.

Use a `###` header for parts 2, 3, and 4 that contains the words "mistake", "why", and "fix" (for example `### Why it happens`, `### The fix`). The validator looks for them.

Bullets: bold 2 to 5 word label, then 1 to 3 sentences with one real detail. Never a single fragment, never a paragraph. A "real detail" is a number, a time, an object, or a scene from the niche, not a made-up statistic or study.

## Prose blocks: 1-3-1

Each prose block has 5 sentences in 3 beats:
- **1 hook** that earns the next line.
- **3 build sentences** that explain, add a detail, then connect to the reader's life.
- **1 landing line** that sums up and leads into the bullets.

Hook types (vary them across the course):
- Bold claim: "Your first price is almost always too low."
- Question: "Why do your best listings get the fewest clicks?"
- Contrarian take: "Professional photos are hurting small shops."
- Small scene: "Last spring a seller showed me 40 listings. Three had sales."
- Honest admission: "I priced my first product at cost for a year."
- Odd fact (most useful): a surprising, specific observation from the niche.

## Selling in the PS (only if there is a paid offer)

The lesson stays free of pitching. The PS carries the offer, and it gets firmer each day.

| Day | Pressure | PS angle (pick one per email) |
|---|---|---|
| 1 | Soft | Cost of waiting: one concrete cost from the brief, one line on what the offer does |
| 2 | Soft | One customer story: before, after, short quote (real only) |
| 3 | Medium | Risk reversal (guarantee), or answer the top question (FAQ) |
| 4 | Medium | Peek inside: one module or resource and what it saves; bonuses |
| 5 | Firm | Real deadline or limited spots, then a clear final ask with a plain exit that names what they keep ("Either way, the 5 lessons stay in your inbox.") |

Rules:
- One PS per email. Tie it to that day's lesson when you can.
- Every PS links to the same offer.
- Skip the PS when there is no offer, the course is for list building only, or the user says no selling.
- Deadlines, spot limits, and guarantees must be true.
- Never write "there is no perfect time / week / moment". Name the concrete cost instead.
- No customer story exists? Do not write one. Use another angle from the table for that day (Day 2 can use the cost-of-waiting or peek-inside angle) and note the swap in the Dropped or changed list.

## Length and style

- Under 1,000 words per lesson. Sections roughly equal.
- "You" throughout. Short sentences. No hedging words (maybe, might, sort of). No em dashes. No "X, not Y" tails.
- Reader feelings and habits ("you hate an empty bowl", "you bought a 50-pack of pads") are questions or conditionals ("If you top up the bowl at every gap..."), never stated as fact.
- Bullet counts follow the material. No "Three causes keep..." lead-ins.
- No closing sayings ("A predictable bowl gives you a predictable door", "Trust takes weeks to earn"). End each section on a concrete action.
- No "Each reason is understandable, and each one costs you X" closers. That is a contrast; state the cost.
- General claims ("puppies need to go soon after eating") carry an example, a time, or a brief fact in the same sentence. A statistic the user did not give is `[NEED: source]`.
- No unbacked superlatives ("the most common mistake", "behind more wake-ups than anything else") unless the user gave the data.
- Each fix names the paid method's own step or routine when there is a paid offer, so the lesson is the sender's, not generic advice.
- Run `python3 scripts/eec_tools.py validate` on the offer and all 6 emails. Fix every FIX line before delivering.
- Scannable on a phone in 30 seconds: headers, bullets, white space.
