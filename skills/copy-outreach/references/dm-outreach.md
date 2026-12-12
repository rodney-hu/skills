# DM Outreach (Platform-Agnostic)

Works on LinkedIn, X, Instagram, Slack, or any 1-to-1 direct message inbox. The channel changes; the psychology does not. A DM inbox is a chat, not an email client. If it reads like a cold email pasted into chat, it gets ignored.

## Core Principles

- **Sound like a peer, not a rep.** Casual, direct, zero formality.
- **Short beats thorough.** 15 to 50 words total. 1 to 3 short lines.
- **Permission before delivery.** Never drop a link, deck, or Loom in message 1. Ask if they want it first.
- **One idea, one question.** Never stack two asks.
- **No sign-off.** Do not write "Best regards, [Name]" in a DM.
- **No links, bold, bullets, or em dashes in touch 1.**

## Angles

Pick the angle that fits the trigger. Write fresh from real research; never copy examples word for word.

### 1. Conversion-Gap / Pre-Built Asset (Cold)

Best when you spotted a clear gap on their site, funnel, or content and built (or can send) something specific for them.

**Structure:**
- Line 1: Specific observation + what it likely costs them.
- Line 2: What you built or spotted that fixes it (keep it concrete, no jargon).
- Line 3: Low-friction yes/no ask.

**Example:**
> Hey [Name], noticed your site sends everyone straight to a booking page with no way to capture visitors who aren't ready yet.
>
> Put together a quick mockup of a capture flow tailored to [their audience].
>
> Mind if I send it over?

### 2. Warm / Engagement Trigger

Best when they posted, commented, launched something, hired, or engaged with your content.

**Structure:**
- Line 1: Reference the exact post, comment, or move (specific detail, not "great post").
- Line 2: One relevant observation or question that opens a real exchange.

**Example:**
> Saw your breakdown on [specific topic]. The part about [specific point] stood out.
>
> Are you handling [related workflow] in-house right now or testing outside help?

### 3. Offer Validation / Research (No Pitch)

Best when testing a new offer, angle, or niche and a real conversation matters more than a yes.

**Structure:**
- Line 1: Why you are reaching out to them specifically.
- Line 2: One simple question they can answer in two sentences.

**Example:**
> Hey [Name], I'm talking to a few [role/niche] about how they handle [specific problem].
>
> Curious what's been the biggest bottleneck on your end with [problem]?

### 4. Audience-First (Asset for Their People)

Best when the strongest hook is helping their clients, readers, or audience directly.

**Structure:**
- Line 1: Specific observation about who they serve.
- Line 2: What you built that their audience can use.
- Line 3: Permission ask.

**Example:**
> Hey [Name], noticed you work mostly with [specific audience] navigating [specific challenge].
>
> Built a short resource that helps them [specific outcome] before they're ready to hire.
>
> Want me to send it over to see if it's useful for your people?

### 5. Finished-Asset Drop (Warm, 3 Touches, 5 Messages)

Best for 1st-degree connections when the custom asset is already live (for example a calculator built for their audience). The asset is the message, so the link goes in touch 1. This is the one exception to "no links in touch 1". Lowercase, casual, each message one line. Load each message into its own field in your DM sender tool.

| Touch | When | Field | Message |
|---|---|---|---|
| 1 | Day 1 | `asset_dm` | `hey <First>, I made a calculator to help your <audience> <specific outcome>` |
| 1 | Right after | `asset_link` | `lmk if this is useful: <url>` |
| 2 | Day 4, no reply | `offer` | `its made for your brand and your audience` |
| 2 | Right after | `offer_bonus` | `i can send over the email copy too if you want` |
| 3 | Day 7, no reply | `referral` | `is there a better person on the team to share this with?` |

- Only touch 1 changes per lead. Touches 2 and 3 stay word for word.
- Write the bonus (the email copy) only after a yes.
- A reply stops the sequence. Never send a later touch to someone who replied.
- Never say "AI" in the messages. One link only.
- CSV header for upload: `linkedin_url,first_name,last_name,title,company,asset_dm,asset_link,offer,offer_bonus,referral`
- Quote any CSV field that holds a comma (`asset_dm` always does, `title` often does). One row per lead.

**Filling touch 1**
- `<audience>`: the lead's clients in plain words from their site ("practice owners", "landscape owners").
- `<specific outcome>`: what the asset shows those clients, one short phrase, about 8 words or fewer.
- Plain words first. Write it the way the lead's client would say it out loud. No metric names or jargon ("conversion rate", "break-even", "CAC") when an everyday phrase works. Short beats complete.
- Good: `hey Sam, I made a calculator to help your practice owners see the ROI of their ad budget`. Too wordy: `...see the conversion rate a podcast test needs to pay off`.
- `<url>` is the live asset link.
- Run `copy-edit` on every `asset_dm` line. Light edits only: keep the words and the line shape.

**Self-check**
- CSV header matches exactly, 10 columns.
- `asset_dm` starts `hey <First>, I made a calculator to help your`. `asset_link` starts `lmk if this is useful: https://` and the URL opens.
- `offer`, `offer_bonus`, `referral` match the table word for word.
- No "AI", no em dashes, all lowercase except the first name and "I".
- Never message a lead who already replied. Show the batch to the sender before any upload. Load with the campaign OFF.

## DM Follow-Ups (Touches 2 to 3)

Keep DM follow-ups lighter and fewer than email. Two follow-ups max unless they engage.

### Touch 2: Light Bump + New Angle (Day 3 to 5)

Under 20 words. Add one small piece of context or proof; do not repeat touch 1.

**Example:**
> Quick follow-up here. Happy to send the 2-minute walkthrough if it's useful, no pressure either way.

### Touch 3: Clean Close (Day 10 to 14)

Under 15 words. Assume timing is off, leave the door open.

**Example:**
> Figured timing might be off. If [problem] comes back up later, just ping me here.

## DM Self-Check

- Under 50 words?
- Reads like a real chat message, not a pasted email?
- No links (except the Finished-Asset Drop's `asset_link`), no bullets, no em dashes, no formal sign-off?
- Specific trigger grounded in real research?
- Low-friction ask (never "got 15 minutes this week?")?
