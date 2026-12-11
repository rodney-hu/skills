# Humanize rules

These rules sit **on top of** the root No AI Slop rules (your global `CLAUDE.md` or `AGENTS.md`). Apply the root rules first. This file holds only what they don't cover: edit-specific principles and extra patterns. Where the two disagree, the root rules win.

Anything the root rules name (their cut list, banned words, structure, formatting, and score) is not repeated here.

## Edit principles

- **Keep the facts.** Never add stats, quotes, examples, customers, or opinions. Adding a cause, a timeline, or a feeling, or dropping a qualifier ("most", "starting at"), also changes a fact. Flag a missing source as `[NEED: ...]`.
- **Reading taste.** The writer's vocabulary is a voice choice. Where they spent words is a priority choice. What they left out is a scope choice. Match all three.
- **Smallest edit that works.** Leave strong human lines alone, even rough ones. If you can't say why a change is better, undo it.
- **Cut in proportion.** Cut as much as the slop, no more. Fix real tangles only; keep spoken cadence and changes in pace.
- **Portability test.** If a sentence could move unchanged to another person, company, or product, cut it or ground it in a fact from the writer.

## Extra words to cut

Banned on top of the root list: utilize, facilitate, encompass, streamline, powerful, innovative, transformative, paradigm shift, supercharge, beacon, multifaceted, meticulous, paramount, "this is huge".

Replace a vague adjective with the fact it stood for: `innovative` → what it does that others don't; `powerful` → what it handles; `streamline` → the step it removes. No fact? Write `[NEED: ...]`.

Extra filler (cut unless it carries real voice): just, honestly, simply, actually, very, quite, basically, obviously, of course, fundamentally, importantly, inherently, inevitably, "at the end of the day", "when it comes to", "at its core", "in today's world", "in the age of", "in terms of", "with regard to", "going forward", "a total of", "as a matter of fact", "the fact of the matter is", "it should be understood", "last but not least", "in the final analysis", "to all intents and purposes", "all things being equal".

Stiff swaps: see `word-swaps.md`.

## Extra patterns

| Tell | Examples | Fix |
|---|---|---|
| Negation list | "No setup call, no templates, no waiting on IT." "Not a X. Not a Y. A Z." | Say what does happen, using only facts in the text; else `[NEED: ...]`. Keep at most one real absence |
| Trailing pile-on | "...the data you have, no exports, no spreadsheets." | End at the claim; give the benefit its own sentence |
| Colon reveal | "The best part: it learns." | Write a plain sentence. Colons are for lists, labels, quotes |
| Self-answered question | "The result? 3x faster." "What if I told you..." "Plot twist:" | Delete the question, keep the answer |
| Stock opener | "In today's fast-paced world", "Whether you're X or Y", "Say goodbye to", "X, reimagined", "Welcome to" | Open with the problem or fact |
| Faux insight | "What most people get wrong", "Here's what nobody tells you", "The part everyone misses" | Delete; state the claim |
| Metadiscourse | "the key point is", "as you can see", "this distinction matters", "that last part matters more than it sounds", extra "in other words" | Delete; state the fact |
| Synonym cycling | "The agent reviews... The assistant scores... The tool suggests..." | Repeat the clear noun or merge |
| Weak CTA | "Click here", "Learn more", "See how we can help" | Name it as weak. Write a verb plus the result, using facts in the copy; else `[NEED: ...]` |
| Redundant pair | "plan, execute, and monitor... from start to finish" | Keep one of the two |
| Stiff linkers | moreover, furthermore, in addition, on the other hand | Cut, or use "and", "but", "so" |
| False range | "from startups to enterprises" with no real scale | Name the actual group |
| Formula challenges | "Despite its strengths, X faces challenges..." | Name the real limit with an example |
| Summary ending | "In summary", "In conclusion", "Ultimately", "Overall", a recap paragraph | End on the clearest point or next step |
| Knowledge disclaimer | "as of [date]", "based on available information" | Delete |
| Essay shape | Thesis up top, restated at the end | Cut the restatement |

## Extra formatting

- Headings in sentence case. No heading over a two-sentence section.
- Use prose when 2 to 3 sentences read better than bullets.
- Sentence case after a colon, unless a name, title, or code needs a capital.

## Leave alone

- FAQ questions and a reader's own question.
- One real absence near a CTA ("No card required").
- Three-item lists where each item is a named feature, and CTA microcopy. Habit triplets of verbs or adjectives get cut to the ones the copy backs.
- Trailing clauses that add a new fact ("Imports run nightly, keeping your existing IDs").
- Customer quotes and testimonials: never rewrite. Flag what is missing as `[NEED: ...]` and list 2 to 3 questions to ask the customer.
