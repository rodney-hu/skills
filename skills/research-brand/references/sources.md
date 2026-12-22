# Sources

How to pull each source. All of them fill the same template: `brand-profile-template.md`.

**Fetch waterfall (free first, Firecrawl on escalation):**
1. **Cache + free parallel fetch:** Run `python3 scripts/fetch_page.py --cache _cache/<slug> --discover "<url>"` to save clean markdown to `_cache/<slug>/` and discover internal pages into `_cache/<slug>/urls.json` (from homepage links and `/sitemap.xml`). Then batch-fetch the selected key pages in one parallel call: `python3 scripts/fetch_page.py --cache _cache/<slug> "<url1>" "<url2>" ...`.
2. **Escalate only when needed:** For any URL that prints `ESCALATE_FIRECRAWL` (JS-rendered, `<250` words, or bot-blocked), run `firecrawl scrape "<url>" --only-main-content -o <cached-path>`. Only run `firecrawl map "<url>"` if `urls.json` found fewer than 3 pages.
3. **Free web search:** Use built-in web search (0 Firecrawl credits) for thin pages, LinkedIn/YouTube snippets, and reviews. If you must use `firecrawl search`, run `firecrawl search-feedback <id> --rating good --silent &` to refund 1 credit.
4. **Read from disk selectively:** Inspect cached `.md` files rather than dumping raw scrapes into chat history. If Firecrawl is unavailable for an escalated page, add `"Firecrawl not available"` to `quality_notes`.

**Budget:** `standard`: up to 6 page fetches and 3 searches. `quick`: up to 4 page fetches and 2 searches. Stop early once Offer, Niche, Voice, and Proof are clear and you have 3 observations.

**Save sources as you go.** Every voice line, proof point, and observation needs its URL.

If a fetch returns thin text (under ~500 words, common on JavaScript-heavy pages), add web search before you give up. If it is still under 200 words, stop with `INSUFFICIENT_DATA`.

---

## Website

**Discover pages first (`--discover`),** then batch-fetch in order: home, `/about`, `/services` or `/products` or `/solutions`, `/pricing`, one sales or landing page linked from the main CTA, `/blog` (titles only). In `quick` mode, fetch home, `/about`, `/pricing`, and one offer page.

| Section | Best place to look |
|---|---|
| Offer | Hero headline and subhead, pricing page, main CTA button |
| Named method | Repeated branded terms, "our process" or "how it works" blocks |
| Niche | "Who we help", "for…" lines, case study industries |
| Voice | Hero copy, about page, a blog post intro. Skip legal and footer text |
| Proof | Logo bars, testimonials, case studies, "as seen in" |
| Observations | Newest blog post or launch, changelog, hiring page, the gap between their promise and their CTA |

**Watch out:** hero copy is often filler ("we help businesses grow"). If that is all there is, take voice lines from the about page or a blog post, and flag `THIN_DATA` if still generic.

**Search if thin:** `"<brand>" pricing OR reviews`, `site:<domain>`.

---

## YouTube

**Normalize first:** `@handle` → `https://www.youtube.com/@handle`. A `youtu.be/…` video link: open it and find the channel.

**Fetch:** channel home, `/about`, `/videos` (recent titles), `/playlists`. Channel pages are often thin, so always run at least two searches:
- `"<channel name>" YouTube`
- `"<channel name>" course OR newsletter OR community`

Open 1 or 2 video pages from the results. Video descriptions show CTAs and links more reliably than the channel page.

| Section | Best place to look |
|---|---|
| Offer | Links in About and video descriptions (course, coaching, product) |
| Named method | Branded terms repeated across titles |
| Niche | Channel bio, who titles speak to ("If you're a…") |
| Voice | Video titles (copy 3 real ones), description openers |
| Proof | Subscriber count, named clients, press |
| Observations | Latest video topics, a series they started, what they sell vs. what they talk about |

**Use the @handle, not the name,** in the header. Many creators share names.

**Stop if:** the channel is private or deleted, or fewer than 3 videos are visible.

---

## LinkedIn

Company pages and profiles are often behind a login, so plan on search.

**Try in order:**
1. Fetch the page. Take the tagline, About text, follower count, and website link if visible.
2. Search `"<brand>" site:linkedin.com` for cached About text and recent post snippets.
3. Follow the website link and run the **Website** path. Use LinkedIn only to add voice lines and proof.

| Section | Best place to look |
|---|---|
| Offer | About section, featured links, services list |
| Niche | Headline (for people), industry and size (for companies) |
| Voice | Post snippets from search (copy 3 real lines), About text |
| Proof | Followers, named clients in posts, featured media |

**For a person (`/in/…`):** the brand is the person. Use their headline as the one-liner and their posts for voice.

**If gated and no website:** mark offer and proof `THIN_DATA` and ask the user to paste the About text or a few posts.

---

## Other (Instagram, X, Substack, TikTok, podcast)

1. Fetch the profile and take the bio and link in bio.
2. Follow the link in bio. That page usually holds the offer, so run the **Website** path on it.
3. Take voice lines from post captions, tweets, or episode titles (copy them word for word).
4. Search `"<name>" <platform>` if the profile is thin.
