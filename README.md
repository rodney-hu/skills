# Agent Skills (`rodney-hu/skills`)

19 general-purpose skills for GTM research, persuasive copy, design systems/funnels, and build/QA workflows. Each skill is a folder with a `SKILL.md` in the open [Agent Skills](https://agentskills.io) format, so it works in Claude Code, Google Antigravity, Gemini CLI, Cursor, and any agent that reads `SKILL.md`.

*(Personal & private skills, including spec-demo, live separately in `my-skills/` of the private `rodney-hu/foundations` repo. Install them the same way with that repo's link script.)*

## For agents: how to pick a skill

1. Read this catalog before starting a task. Pick the skill whose **Use when** matches, and check **Not for** before you commit.
2. Open that skill's `SKILL.md` and follow it. Chain skills where the table says so.
3. Name the skill(s) you used in your reply. If none fits, say so and say what you used instead.
4. Also check the private catalog in `rodney-hu/foundations` (`my-skills/`): spec-demo and the other personal and client skills live there, not here.

## Install

| Where | How |
|---|---|
| Any agent, any machine | `npx skills add rodney-hu/skills` |
| Claude Code / Antigravity on Rodney's Mac | `scripts/link.sh` (or `00 Foundations/scripts/link.sh`) symlinks `skills/*` into `~/.claude/skills` and `~/.gemini/config/skills`, and `skills/*/agents/*.md` into `~/.claude/agents` |
| claude.ai (chat, Cowork) | `scripts/package.sh <name>` builds `dist/<name>.zip`; upload at Settings → Capabilities → Skills |

## Catalog

### GTM & Prospecting (`gtm-*`)
| Skill | What it does | Use when | Not for |
|---|---|---|---|
| [research-brand](skills/research-brand) | Researches a brand with Firecrawl and writes a Brand Profile (offer, niche, voice, proof, relevance) plus a JSON handoff, from a website, YouTube, LinkedIn, or other public profile | Researching a brand before outreach, copy, or a campaign brief | Audience personas or messaging (use research-audience); visual style (use design-system) |
| [research-audience](skills/research-audience) | Researches a brand's audience with Firecrawl (site, reviews, testimonials, communities) and outputs one JSON file: B2B or B2C ICP, pains with cost of inaction, real quotes, and core messaging elements | Audience research or messaging inputs for a brand; run after research-brand | Researching the brand itself (research-brand); finished emails, pages, posts (copy-funnel, copy-social) |
| [research-competitor](skills/research-competitor) | Finds a brand's competitors from a URL or text with Firecrawl, tears down their offers, funnels, ads, and reviews, and outputs one JSON file of best practices, proven campaigns, market gaps, differentiation angles, and quick wins | Competitor analysis, market research, or finding how a brand can stand out | Researching the brand itself (research-brand) or its buyers (research-audience) |
| [gtm-youtube-scout](skills/gtm-youtube-scout) | Finds and qualifies YouTube channels (10K–50K subs, long-form ≥7m) with real audiences and no conversion funnel | Finding YouTube creators to pitch | Researching one known company |
| [gtm-campaign-brief](skills/gtm-campaign-brief) | Builds a one-page campaign brief (goal, audience, offer, core message, concept, channels, asset list, timeline) from research-brand and research-audience outputs, with a funnel gap check and JSON handoff | Planning a campaign for a client or prospect; run after research-brand and research-audience (research-competitor optional) | Writing the assets (use copy-funnel) or cold outreach (use gtm-cold-email) |
| [gtm-cold-email](skills/gtm-cold-email) | Writes short, deliverability-safe cold outreach emails (gap pitch, no-pitch validation, same-thread follow-ups) | Before drafting any cold email or follow-up | Newsletters or warm emails |
| [gtm-clay-challenge](skills/gtm-clay-challenge) | Generates Clay Cup-style practice briefs with rubrics or timed 30-question data drills | Clay practice, drills, hints | Real prospecting |

### Copy & Offers (`copy-*`)
Copy stack order: `copy-offer` (what you sell) → `copy-funnel`, `copy-social`, or `gtm-cold-email` (the asset) → `copy-hypnotic` (persuasion layer) → `copy-edit` (final polish).

| Skill | What it does | Use when | Not for |
|---|---|---|---|
| [copy-hypnotic](skills/copy-hypnotic) | Writes persuasive copy using presuppositions, pacing and leading, embedded commands, and open loops | Writing persuasive sales pages, VSLs, emails | Tightening or auditing existing copy (use copy-edit) |
| [copy-offer](skills/copy-offer) | Builds a productized service offer: V5 offer script, package naming, two-tier pricing, anchoring, and objection handling | Pricing or packaging a service offer | Writing the landing page itself |
| [copy-edit](skills/copy-edit) | Runs Seven Sweeps editing, Expert Panel scoring, content refreshes, and anti-AI slop detection/humanizing | Editing, de-AI-ing, or auditing any copy, including landing page copy audits | Writing new copy from scratch |
| [copy-funnel](skills/copy-funnel) | Writes owned-funnel copy: lead magnet offers, 5-day email courses, opt-in/bridge/thank-you/sales pages, and welcome, abandoned cart, book-a-call, pre-launch, launch, broadcast, and nurture emails | Building a funnel, lead magnet, email course, or lifecycle/launch emails | Cold outreach (use gtm-cold-email) |
| [copy-social](skills/copy-social) | Writes LinkedIn and X hooks, short and long posts, threads, replies, repurposing, hook teardowns, profile audits, 4-week content calendars, and content interview questions | Any social post, hook, thread, reply, or content plan | Emails and pages (use copy-funnel) |

### Design & Funnels (`design-*`)
| Skill | What it does | Use when | Not for |
|---|---|---|---|
| [design-funnel](skills/design-funnel) | Builds a deployable React JSX or HTML multi-step funnel prototype or brand-matched offer landing page (challenge, course, sprint, bootcamp, workshop) | Building a funnel or offer landing page prototype | Auditing an existing page (pair copy-edit with design-system's audit checklist) |
| [design-system](skills/design-system) | Builds a reusable design system from scratch, or audits and hardens an existing one with automated token guards | Building tokens or components, or auditing visual consistency | One-off page builds |
| [design-skill-packager](skills/design-skill-packager) | Packages any design system from a custom prompt or website URL into portable `SKILL.md` + `DESIGN.md` files (TypeUI / `awesome-design-skills` format) | Turning a site or design system into a portable design skill | Building pages |

### Build & QA (`build-*`)
| Skill | What it does | Use when | Not for |
|---|---|---|---|
| [build-blueprint](skills/build-blueprint) | Turns a raw idea into an MVP-first PRD or Blueprint Document with a 3B execution plan | A raw idea that needs a PRD or MVP plan | Specs with pass/fail checks (use build-eval-loop) |
| [build-eval-loop](skills/build-eval-loop) | Turns a rough ask into a goal contract (Spec Mode) and iterates builds against pass/fail checks with a read-only reviewer and score ratchet | Spec-driven builds iterated against checks | Early ideation |
| [build-n8n](skills/build-n8n) | Plans, builds, debugs, and reviews n8n workflows using deterministic, modular, schema-first principles | Designing, fixing, or reviewing n8n workflows | Non-n8n pipelines (use build-qa-audit) |
| [build-qa-audit](skills/build-qa-audit) | Audits workflows, services, and pipelines (n8n, Next.js, Supabase, scrapers) for reliability, data integrity, and security | Stress-testing pipelines and services for reliability and security | Copy or design audits |

## Repo layout

```
skills/<name>/SKILL.md     the skill (plus references/, scripts/, assets/, agents/ as needed)
scripts/link.sh            symlink skills into local agent folders and prune stale links
scripts/package.sh         zip skills for claude.ai upload
```

## License

MIT. See [LICENSE](LICENSE). Third-party credits in [NOTICE.md](NOTICE.md).
