# Data-Race Drill: Template and Question Design

Clay Cup's live elimination rounds use a fixed workbook of 30 numeric questions, tiered by difficulty, scored by points, built cold in Clay under a 20-minute clock. This is a speed and fundamentals drill, not a scenario: no ICP, no messaging, just "can you get your tool to answer this fast and correctly."

## The template

```markdown
# Data Race: [Theme, e.g. "SaaS Landscape" or Notion's Competitive Set]

**Objective:** Score as high as possible in 20 minutes, using only [Clay / your
tool]. Build from a blank table: no pre-built templates, no AI-builder shortcuts.

**Scoring:** Easy = 100 pts each (×10 = 1000), Medium = 200 pts each (×10 =
2000), Hard = 300 pts each (×10 = 3000). Max score: 6000.

## Easy (100 pts each)
1. ...
2. ...
...(10 total)

## Medium (200 pts each)
11. ...
...(10 total)

## Hard (300 pts each)
21. ...
...(10 total)

**Do not look up the answers before building.** The exercise is the workflow,
not the trivia.
```

## Question design principles

- **Every question must be answerable by enrichment:** a lookup, an AI column, a formula, or a chain of those. If it can't be answered by enriching a table, it doesn't belong in this drill.
- **Easy tier:** single-lookup facts about one company — headcount, follower count, founding year, funding raised, HQ location.
- **Medium tier:** a comparison or simple calculation across two entities — a difference, a ratio, a sum. E.g. "What is the difference between the founding years of X and Y?"
- **Hard tier:** chained lookups or multi-step calculations — requires combining 2–3 enriched data points, possibly across more than two companies, or a derived metric (e.g. "average headcount growth rate across these 3 companies over the last year").
- **Use real, enrichable companies** — either well-known ones (mirrors the actual competition's use of HubSpot, Airtable, Linear) or, if this drill is themed around a company the user gave you, that company plus its real competitors/peers.
- **Vary the data source implied per question.** Don't make all 30 pull from the same single enrichment type (e.g. don't make every question a LinkedIn follower count). Mix firmographic, social, funding, and product-signal questions so the drill exercises different integrations.

Checks, nudges, and harder or easier versions: see SKILL.md Step 3 and Rules.
