# Cold Email Rules and Framework Library

The full rule set for cold email copy. Angle files (`angles/`) hold the ready structures. This file holds the shared rules, the framework library, and sequence routing. When an angle file and this file disagree, the angle file wins for that angle.

## 1. Structure rules

- **Length:** 25 to 50 words in the body for touch 1. Hard cap 100 words.
- **Layout:** one sentence per paragraph, with a blank line after every sentence. It must scan on a phone without scrolling.
- **Reading level:** about 4th grade. Short words, active voice, natural contractions (don't, it's, we'll).
- **Subject line:** 1 to 5 words. Lowercase. Reads like an internal note ("discovery call drop-off", "quick question"). No emojis, exclamation points, or sales phrases.
- **Opening line:** start on the observation. It shows in the inbox preview, so never spend it on filler like "I hope this finds you well".
- **Greeting:** "Hi [first name],".
- **Sign-off:** "Thanks," then first name only. No title, company, or signature block in touch 1.
- **Plain text only in touch 1:** no links, images, bold, bullets, or attachments.

## 2. Anti-slop filter

Run every draft through this list before returning it. The global No AI Slop rules also apply and win on any conflict.

1. **Banned connectors:** additionally, moreover, furthermore, however, therefore, in addition, consequently, indeed.
2. **Banned jargon:** streamline, leverage, optimize, utilize, synergize, crucial, landscape, next-gen, paradigm shift, revolutionary.
3. **Formatting:** no em dashes, no bold phrases, no exclamation points, no hype adjectives (groundbreaking, game-changing).
4. **Sentence mix:** most sentences under 10 words, with a few longer ones so it does not read like a metronome.
5. **Tone:** a peer writing to a peer. No subservient lines ("Thank you for your valuable time") and no empty praise ("Congrats on your impressive growth"). A compliment is allowed only when it names one specific, real thing.

## 3. Picking the trigger

Lead with a real, recent, checkable event. Rank leads by signal strength:

| Signal | What it suggests | Best role to reach | Priority |
|---|---|---|---|
| Hiring for the problem you solve | Budget is set aside for it now | Head of the team that is hiring | High |
| New leader in the seat | They review vendors in their first 90 days | The new leader | High |
| Tool added or dropped | The stack is in motion | The owner of that tool | Medium |
| New funding | Pressure to grow fast | Founder or head of growth | Medium |
| Visible conversion gap on their site or content | A leak they may not see | Founder or owner | Use the gap pitch angle |

No real trigger means no email. Ask for one before writing.

## 4. Framework library

### Default: 4-stage observation model

1. **Observation:** a specific, checkable signal (1 sentence).
2. **Connection:** the problem that signal likely creates for them.
3. **Credibility:** one real result or number. Skip this stage when no real proof exists. Never invent one.
4. **Call to conversation:** one low-friction, interest-based question.

### Classic frames

- **PAS (Problem, Agitate, Solve):** name the problem, show what it costs to ignore, offer the fix as the next step.
- **BAB (Before, After, Bridge):** their current state, the better state, and what you do as the bridge.
- **SAS (Star, Arc, Success):** a peer client, the challenge they had, and the measured result. Use only with a real client and real numbers.

### Playbooks

| Playbook | Use when | Shape |
|---|---|---|
| Plain value | You want the clearest, lowest-friction pitch | Why you are writing. What you do, in plain words. Why it matters to their role. One question. |
| Referral | Big company, unsure who owns the problem | Name the team or function. Ask if they own it. Say why you think they might. Restate the reason you wrote. |
| Competitor | They use a known rival tool | Name the vendor plainly. Grant that it is a solid choice. Name one real, specific limit. Ask how they handle it. |
| Feedback or beta | Testing an offer before building it | See `angles/offer-validation.md`. |
| Permission video | Service business, you spotted a fixable bug | Name the bug (slow mobile page, broken signup). Ask if they want a 90-second video on the fix. On a yes, record under 2 minutes and close with an offer to chat. |

## 5. Sequence routing

Every follow-up goes in the same thread and shifts the angle. Never resend the pitch. Touch timing and wording live in `angles/follow-up.md`.

| Touch | Angle |
|---|---|
| 1 | Core problem hook (4-stage model or PAS) |
| 2 | Proof or a fresh take on the cost |
| 3 | A useful resource or a market shift, no pitch |
| 4 | Clean close: timing is off, door stays open |

Behavior rules:
- A reply stops the sequence. Answer by hand.
- A prospect who opens many times or clicks gets flagged for a manual, personal touch instead of the next automated step.

## 6. Deliverability notes

Copy choices that protect the inbox. Domain, DNS, warmup, and volume setup are out of scope for this skill.

- Send from a person's name (first.last@), never sales@ or info@.
- Turn off open tracking. The hidden pixel can trip spam filters.
- No links or images in touch 1.
- Pause a campaign if hard bounces pass 2% or spam complaints pass 0.1%.
- Test one change at a time (subject or body, never both), with about 200 contacts per variant before you judge it.
