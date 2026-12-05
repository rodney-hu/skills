# Contact Lookup & Funnel Signal Reference

## Contact Lookup Sequence (run in order, stop when found)

No API keys required — use `web_search` and `web_fetch` on publicly available data.

1. **YouTube About Tab (`web_fetch` `https://www.youtube.com/@[handle]`):** "View email address" text, Details email, or external links.
2. **Channel & Video Descriptions:** scan 2–3 recent descriptions for email addresses or "for business inquiries" links.
3. **Linked Website:** `web_fetch` homepage and `[domain]/contact` or `/about`.
4. **Instagram Bio:** search `"[channel name]" Instagram` and `web_fetch` profile for bio email.
5. **Hunter.io Domain Search:** search `site:hunter.io "[domain]"` or `"[domain]" email contact` for format patterns.
6. **LinkedIn:** search `"[creator name]" LinkedIn`.
7. **Twitter/X Bio:** search `"[channel name]" Twitter OR X`.

### Contact Status Labels

| Label | Meaning |
|---|---|
| ✅ Email confirmed | Direct email address found and recorded |
| 🔗 Website contact form | Contact form URL recorded |
| 📸 Instagram DM | Instagram handle available for DM |
| 🐦 Twitter/X DM | Twitter/X handle available |
| ⚠️ Not found | No contact method located — manual search needed |

**Rules:** Always check About tab first; never fabricate or guess emails; if contact info is absent, flag for manual comment/community post outreach.

---

## Funnel Signal Detection Reference

### Strong Funnel Signals (DISQUALIFY)
- "Join my course" / "Enroll now" / "Buy now"
- Links to Teachable, Kajabi, Thinkific, Podia, Gumroad, or similar
- "Join our community" + Skool, Circle, Mighty Networks, Patreon
- "Download my free guide" / "Get the free resource" + link

### Partial/Weak Funnel Signals (FLAG, don't disqualify)
- "Follow me on [social]" (no product behind it)
- Generic app link (not a conversion funnel)
- Affiliate links only (not an owned list)
- Patreon mentioned with no active tiers / very low patron count
- "DM me for info" (informal, no system)

### No Funnel Signals (IDEAL)
- Description ends with subscribe CTA only; About tab has zero external links
- Only monetization is YouTube AdSense; no pinned product announcement

---

## Example Prospect Entries

**Faceless channel:**
```
Channel: Psychomystic
Handle: youtube.com/channel/UCY7yhiXwkZ6jgjCOM_l6PQA
Subs: 47K (confirmed via VidIQ)
Last Upload: 3 days ago (confirmed via vidiq_channel_videos)
Creator Format: Faceless / voiceover narration
Niche: Shadow work / Jungian psychology / spiritual awakening
Funnel Status: None detected — description ends with "Subscribe to begin your journey within." Zero external links.
Prospect Score: 8/10
Pitch Angle: "You've built an audience of seekers. We can build the system that turns that attention into a list of pre-qualified leads — without changing what makes your content work."
Contact Info: ⚠️ Not found — recommend YouTube community post or comment outreach.
```

**On-camera creator:**
```
Channel: [Example Creator]
Handle: youtube.com/@example
Subs: 42K (confirmed via VidIQ, +8% growth in last 30 days)
Last Upload: 1 day ago (confirmed via vidiq_channel_videos)
Creator Format: On-camera — named host, personal brand
Niche: Breathwork / nervous system regulation / somatic healing
Funnel Status: None detected — 3 video descriptions checked, no links. About tab has only Instagram link.
Prospect Score: 8.5/10
Pitch Angle: "42K people trust your face, your voice, your methods. Right now they watch and leave. Turning viewers into an owned email list builds warm pipeline without changing your videos."
Contact Info: ✅ Email confirmed — hello@[domain].com found on website contact page.
```
