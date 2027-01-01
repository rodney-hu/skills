> **Mirror repo. Do not edit here.** This repo is an auto-generated mirror of `rodney-hu/foundations/skills`. Do not commit or open pull requests here. Edit public skills in `rodney-hu/foundations` under `skills/`.

# Agent Skills (`rodney-hu/skills`)

17 general-purpose skills for GTM research, persuasive copy, design systems/funnels, and build/QA workflows. Each skill is a folder with a `SKILL.md` in the open [Agent Skills](https://agentskills.io) format, so it works in Claude Code, Google Antigravity, Gemini CLI, Cursor, and any agent that reads `SKILL.md`.

*(Personal and private skills live separately in a private repo and are not listed here.)*

## For agents: how to pick a skill

1. Read this catalog before starting a task. Pick the skill whose **Use when** matches, and check **Not for** before you commit.
2. Open that skill's `SKILL.md` and follow it. Chain skills where the table says so.
3. Name the skill(s) you used in your reply. If none fits, say so and say what you used instead.
4. Personal and client skills are not in this catalog. If none here fits, say so.

## Install

| Where | How |
|---|---|
| Any agent, any machine | `npx skills add rodney-hu/skills` |
| Claude Code / Antigravity on Rodney's Mac | `scripts/link.sh` (or `00 Foundations/scripts/link.sh`) symlinks `skills/*` into `~/.claude/skills` and `~/.gemini/config/skills`, and `skills/*/agents/*.md` into `~/.claude/agents` |
| Always-on writing rules | Add `@~/<path-to-repo>/rules/anti-slop-rules.md` to `~/.claude/CLAUDE.md`; paste the same text into claude.ai Settings → Instructions for Claude |
| claude.ai (chat, Cowork) | `scripts/package.sh <name>` builds `dist/<name>.zip`; upload at Settings → Capabilities → Skills |

## Catalog

### Research (`research-*`)
| Skill | What it does | Use when | Not for |
|---|---|---|---|
| [research-brand](skills/research-brand) | Researches a brand with Firecrawl and writes a Brand Profile (offer, niche, voice, proof, relevance) plus a JSON handoff, from a website, YouTube, LinkedIn, or other public profile | Researching a brand before outreach, copy, or a campaign brief | Audience personas or messaging (use research-audience); visual style (use design-system) |
| [research-audience](skills/research-audience) | Researches a brand's audience with Firecrawl (site, reviews, testimonials, communities) and outputs one JSON file: B2B or B2C ICP, pains with cost of inaction, real quotes, and core messaging elements | Audience research or messaging inputs for a brand; run after research-brand | Researching the brand itself (research-brand); finished emails, pages, posts (copy-asset, copy-social) |
| [research-competitor](skills/research-competitor) | Finds a brand's competitors from a URL or text with Firecrawl, tears down their offers, funnels, ads, and reviews, and outputs one JSON file of best practices, proven campaigns, market gaps, differentiation angles, and quick wins | Competitor analysis, market research, or finding how a brand can stand out | Researching the brand itself (research-brand) or its buyers (research-audience) |

### GTM (`gtm-*`)
| Skill | What it does | Use when | Not for |
|---|---|---|---|
| [gtm-campaign-brief](skills/gtm-campaign-brief) | Builds a one-page campaign brief (goal, audience, offer, core message, concept, channels, asset list, timeline) from research-brand and research-audience outputs, with a funnel gap check and JSON handoff | Planning a campaign for a client or prospect; run after research-brand and research-audience (research-competitor optional) | Writing the assets (use copy-asset) or 1-to-1 outreach (use copy-outreach) |
| [gtm-clay-challenge](skills/gtm-clay-challenge) | Generates Clay Cup-style practice briefs with rubrics or timed 30-question data drills; Clay by default, any GTM tool works | Clay or GTM practice, drills, hints | Real prospecting |

### Copy & Offers (`copy-*`)
Copy stack order: `copy-offer` (what you sell) → `copy-asset`, `copy-social`, or `copy-outreach` (the asset) → `copy-edit` (final polish).

| Skill | What it does | Use when | Not for |
|---|---|---|---|
| [copy-offer](skills/copy-offer) | Builds and prices a productized service offer: positioning line, V5 offer script, named package, two tiers, anchored price, and close scripts. Reads research-brand and research-audience JSON | Pricing or packaging a service, or fixing "too expensive" | Free lead magnets or funnel pages (use copy-asset); posts (use copy-social) |
| [copy-asset](skills/copy-asset) | Writes 1-to-many owned conversion assets: lead magnet offers, 5-day email courses, landing/website/opt-in/bridge/VSL/thank-you/sales pages, newsletters, and welcome, abandoned cart, book-a-call, pre-launch, launch, broadcast, and nurture emails | Building owned web pages, funnels, lead magnets, email courses, newsletters, or lifecycle/launch emails | Public social content (use copy-social); 1-to-1 outreach (use copy-outreach) |
| [copy-social](skills/copy-social) | Writes 1-to-many public social content: LinkedIn and X hooks, short and long posts, threads, replies, repurposing, hook teardowns, profile audits, 4-week content calendars, and client interview questions | Any social post, hook, thread, reply, video script, or content plan | Owned emails and pages (use copy-asset); 1-to-1 outreach (use copy-outreach) |
| [copy-outreach](skills/copy-outreach) | Writes 1-to-1 outbound messages: deliverability-safe cold emails (gap pitch, no-pitch validation, same-thread follow-ups) and platform-agnostic cold or warm DMs | Before drafting any cold email, DM, or outbound follow-up | Newsletters or owned email sequences (use copy-asset); public posts (use copy-social) |
| [copy-edit](skills/copy-edit) | Humanizes existing copy: strips AI tells and slop while keeping the writer's voice, flags AI patterns without rewriting, makes point edits, and runs an optional polish pass | "Humanize this", "de-AI this", "does this read as AI", or a final pass before shipping | Writing new copy (use copy-asset, copy-social, copy-outreach) |

### Design & Funnels (`design-*`)
| Skill | What it does | Use when | Not for |
|---|---|---|---|
| [design-funnel](skills/design-funnel) | Builds a calm, short, working HTML or React JSX funnel or landing page. Picks the funnel type by goal, price, and traffic, calls the copy and style skills when they are needed, gives each page its own layout and one custom part, and checks the result with a script | Building or mocking up a funnel or landing page | Writing the copy (use copy-asset); making a design system (use design-system) |
| [design-system](skills/design-system) | Pulls a design system from a website (Firecrawl) or a brief, packages it as portable `SKILL.md` + `DESIGN.md` files, and optionally ships it as code (tokens CSS, Tailwind preset, guard script); also audits an existing system. Holds the `awesome-design-md` library: 134 ready-made brand systems, sorted by category, and the `awesome-design-skills` library: 67 design styles. `design-menu.md` offers both as picks | A design system, style guide, tokens, a site's colors and fonts, a design skill, or hardening a component library | Building pages (use design-funnel) |
| [ui-ux-pro-max](skills/ui-ux-pro-max) | Searchable UI/UX rules and data: styles, palettes, font pairings, UX guidelines, charts, and stack guides. design-funnel runs its review rules on every built page | Designing or reviewing any interface, or picking a style, palette, or fonts | Writing copy (use copy-asset); packaging a design system (use design-system) |
| [diagram-design](skills/diagram-design) | Creates branded diagrams and charts as self-contained HTML and SVG files, with 54 diagram types and PNG, SVG, and PDF export | Drawing a flowchart, process, architecture, or other diagram | Building a landing page (use design-funnel); creating a design system (use design-system) |

### Build & QA (`build-*`)
| Skill | What it does | Use when | Not for |
|---|---|---|---|
| [build-blueprint](skills/build-blueprint) | Turns a raw idea into one project source of truth: a `<slug>-blueprint.md` with fixed tracker keys, an MVP brief, a phase-tagged checklist with Done-when conditions, decisions, and research links; agent-readable and pastes into Notion | Starting a build project from a raw idea | Grading outputs or eval-driven builds (use build-eval); campaign plans (use gtm-campaign-brief) |
| [build-eval](skills/build-eval) | The feedback layer of a build: grades an output at a milestone against core, category (copy, design, code), and project checks, reads blueprint acceptance criteria, ticks or blocks the blueprint task, and can run a build-and-fix loop | Checking an output at a milestone, or an eval-driven code build | Planning a project (use build-blueprint); editing copy (use copy-edit) |
| [skill-audit](skills/skill-audit) | Audits one skill or an entire skills library for structure, progressive disclosure, naming consistency, logic flow, and bloat with a deterministic linter, then outputs prioritized fixes or runs an improvement pass | Auditing a skill, checking skill structure, or simplifying a `SKILL.md` | Grading project outputs (use build-eval); editing prose copy (use copy-edit) |

## Repo layout

```
skills/<name>/SKILL.md     the skill (plus references/, scripts/, assets/, agents/ as needed)
rules/anti-slop-rules.md   always-on writing rules; load from ~/.claude/CLAUDE.md with an @ import
scripts/link.sh            symlink skills into local agent folders and prune stale links
scripts/package.sh         zip skills for claude.ai upload
```

## License

MIT. See [LICENSE](LICENSE). Third-party credits in [NOTICE.md](NOTICE.md).
