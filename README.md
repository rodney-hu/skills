# Agent Skills (`rodney-hu/skills`)

16 general-purpose skills for GTM research, persuasive copy, design systems/funnels, and build/QA workflows. Each skill is a folder with a `SKILL.md` in the open [Agent Skills](https://agentskills.io) format, so it works in Claude Code, Google Antigravity, Gemini CLI, Cursor, and any agent that reads `SKILL.md`.

*(Personal & private skills live separately in `00 Foundations/my-skills/` of the private `rodney-hu/foundations` repo.)*

## Install

| Where | How |
|---|---|
| Any agent, any machine | `npx skills add rodney-hu/skills` |
| Claude Code / Antigravity on Rodney's Mac | `scripts/link.sh` (or `00 Foundations/scripts/link.sh`) symlinks `skills/*` into `~/.claude/skills` and `~/.gemini/config/skills`, and `skills/*/agents/*.md` into `~/.claude/agents` |
| claude.ai (chat, Cowork) | `scripts/package.sh <name>` builds `dist/<name>.zip`; upload at Settings → Capabilities → Skills |

## Catalog

### GTM & Prospecting (`gtm-*`)
| Skill | What it does |
|---|---|
| [gtm-brand-intel](skills/gtm-brand-intel) | Extracts a unified Brand Profile (identity, niche, voice, mechanism, authority, CTAs) from a website, YouTube channel, or LinkedIn URL |
| [gtm-audience-intel](skills/gtm-audience-intel) | Builds an Audience Intelligence Report (ICA, fears, desires, activation moments) and Strategic Insight Bridge; chains with `gtm-brand-intel` |
| [gtm-youtube-scout](skills/gtm-youtube-scout) | Finds and qualifies YouTube channels (10K–50K subs, long-form ≥7m) with real audiences and no conversion funnel |
| [gtm-cold-email](skills/gtm-cold-email) | Writes short, deliverability-safe cold outreach emails (gap pitch, no-pitch validation, same-thread follow-ups) |
| [gtm-clay-challenge](skills/gtm-clay-challenge) | Generates Clay Cup-style practice briefs with rubrics or timed 30-question data drills |

### Copy & Offers (`copy-*`)
| Skill | What it does |
|---|---|
| [copy-hypnotic](skills/copy-hypnotic) | Writes persuasive copy using presuppositions, pacing and leading, embedded commands, and open loops |
| [copy-offer](skills/copy-offer) | Builds a productized service offer: V5 offer script, package naming, two-tier pricing, anchoring, and objection handling |
| [copy-edit](skills/copy-edit) | Runs Seven Sweeps editing, Expert Panel scoring, content refreshes, and anti-AI slop detection/humanizing |
| [copy-x-growth](skills/copy-x-growth) | X (Twitter) growth workflows: strategic replies/quote tweets, cross-platform repurposing, viral hook teardowns, and profile audits |

### Design & Funnels (`design-*`)
| Skill | What it does |
|---|---|
| [design-funnel](skills/design-funnel) | Builds a deployable React JSX or HTML multi-step funnel prototype or brand-matched offer landing page (challenge, course, sprint, bootcamp, workshop) |
| [design-system](skills/design-system) | Builds a reusable design system from scratch, or audits and hardens an existing one with automated token guards |
| [design-skill-packager](skills/design-skill-packager) | Packages any design system from a custom prompt or website URL into portable `SKILL.md` + `DESIGN.md` files (TypeUI / `awesome-design-skills` format) |

### Build & QA (`build-*`)
| Skill | What it does |
|---|---|
| [build-blueprint](skills/build-blueprint) | Turns a raw idea into an MVP-first PRD or Blueprint Document with a 3B execution plan |
| [build-eval-loop](skills/build-eval-loop) | Turns a rough ask into a goal contract (Spec Mode) and iterates builds against pass/fail checks with a read-only reviewer and score ratchet |
| [build-n8n](skills/build-n8n) | Plans, builds, debugs, and reviews n8n workflows using deterministic, modular, schema-first principles |
| [build-qa-audit](skills/build-qa-audit) | Audits workflows, services, and pipelines (n8n, Next.js, Supabase, scrapers) for reliability, data integrity, and security |

## Repo layout

```
skills/<name>/SKILL.md     the skill (plus references/, scripts/, assets/, agents/ as needed)
scripts/link.sh            symlink skills into local agent folders and prune stale links
scripts/package.sh         zip skills for claude.ai upload
```

## License

MIT. See [LICENSE](LICENSE). Third-party credits in [NOTICE.md](NOTICE.md).
