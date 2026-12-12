---
name: copy-outreach
description: "Writes 1-to-1 outbound messages: deliverability-safe cold emails (gap pitch, no-pitch validation, same-thread follow-ups) and platform-agnostic cold or warm DMs (LinkedIn, X, or any direct message). Use before drafting any cold email, DM, or outbound follow-up; not for newsletters or owned email sequences (use copy-asset), public posts (use copy-social), or polishing existing drafts (use copy-edit)."
---

# Outreach Copy

Writes 1-to-1 outbound messages designed to start a real conversation, not close a deal in message one. Covers cold email, platform-agnostic DMs (LinkedIn, X, etc.), and follow-ups. One intake, then load **only** the reference for the channel and angle.

**Not for:** newsletters, email courses, or owned lifecycle sequences (use `copy-asset`), public social posts or replies (use `copy-social`), pricing or packaging an offer (use `copy-offer`), polishing an existing draft (use `copy-edit`).

## Step 1: Intake (one message)

Ask only for what is missing. Never invent facts or proof.

| Input | Why |
|---|---|
| Channel | Email or DM (platform-agnostic: LinkedIn, X, etc.) |
| Angle | Conversion-gap pitch, offer validation, warm/trigger DM, or follow-up |
| Prospect | First name and role or company |
| Trigger | The specific observation, conversion gap, or reason for reaching out now |
| Audience | Who they serve (pull from `research-audience` JSON, `activation_language`, or the `research-brand` JSON keys `relevance` and `observations`, when available) |
| Prior touch | Required for follow-ups: the previous message and any engagement signal |
| Voice | Optional: a brand voice guide or voice skill. Keep outreach plain and peer-to-peer |

## Step 2: Route

| Need | Load |
|---|---|
| Cold email: conversion-gap pitch (6 variations) | `references/angles/pre-sold-protocol.md` |
| Cold email: no-pitch offer validation | `references/angles/offer-validation.md` |
| Cold email: touches 2 to 4 in the same thread | `references/angles/follow-up.md` |
| Cold email rules, trigger picking, frameworks, playbooks, sequence routing | `references/cold-email-sop.md` |
| Cold or warm DM (platform-agnostic) + DM follow-ups | `references/dm-outreach.md` |
| DM drop of a finished custom asset (3 touches, 5 messages) | `references/dm-outreach.md` (angle 5) |

## Step 3: Steps

1. **Pick the channel and angle.** Load only the matching reference file above.
2. **Ground every line in real research.** Replace every placeholder with the actual trigger, prospect detail, and audience language. Never copy reference examples verbatim.
3. **Draft to channel length.**
   - **Cold email:** 25 to 50 words body (100 words hard cap). Subject line 1 to 5 words, lowercase, reads like an internal note.
   - **DM:** 15 to 50 words total (1 to 3 short lines). Reads like a message from a peer, not a formatted email pasted into chat.
4. **Use one low-friction ask.** Interest-based question ("Want me to send it over?", "Open to seeing it?", "Worth a look?"). Never ask for a meeting in touch 1.
5. **Run the self-check** under Done when. Fix any fail before returning.

## Rules

1. **Conversation first, never pitch-slap.** The goal of touch 1 is a reply, not a booked call.
2. **No links, bold text, bullets, or em dashes in touch 1.** Plain text only. Exception: the finished-asset DM drop (angle 5) sends its one link in touch 1.
3. **No fake pleasantries.** Never open with "I hope this finds you well", "Sorry for the cold message", or generic flattery.
4. **One sentence per paragraph (email).** Short 1 to 3 line bursts (DM). 4th-grade reading level, active voice.
5. **No AI tells.** Follow the global No AI Slop rules. Cut "leverage", "streamline", "optimize", "synergize", "moreover", "furthermore", "crucial".
6. **No invented proof.** Never fabricate client results, metrics, or triggers. If a real trigger is missing, ask before writing.
7. **Follow-ups shift the angle.** Same thread, shorter than touch 1, never a copy-paste re-pitch.
8. **First name sign-off only (email).** No title, company name, or signature block in touch 1. DMs need no sign-off.
9. **Draft only.** Never send or schedule outreach automatically.

## Output

- **Email:** Subject line + plain-text body, ready to paste.
- **DM:** Plain-text message (1 to 3 short lines), ready to paste. For multi-touch sequences, label `Touch 1`, `Touch 2`, etc. with suggested wait days.

**Done when:**
- Word count fits the channel (email under 100w, target 25 to 50w; DM 15 to 50w)
- Email subject line is 1 to 5 words, lowercase
- No em dashes, bold text, bullets, exclamation points, or links in touch 1
- No pleasantry opener and no banned AI words
- One low-friction ask only (no meeting request in touch 1)
- Every placeholder is replaced with real research and no proof is invented
- Email ends with first name only (or DM has no stiff sign-off)

## Pairs with

`research-brand` (trigger and Relevance) · `research-audience` (buyer pains and exact words) · `gtm-campaign-brief` (Prospect mode pitch) · `copy-edit` (final de-AI pass)
