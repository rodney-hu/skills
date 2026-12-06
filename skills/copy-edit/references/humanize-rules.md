# Humanize rules

The one rule set for Humanize, Detect, and Point edit. Each rule says what to find and what to do.

## Contents
- Principles
- Words to cut
- Phrases and tone tells
- Contrast constructions
- Structure, rhythm, and format
- Leave alone
- Example

## Principles

- **Keep the writer's voice.** Keep their words, spoken rhythm, bluntness, humor, and honest doubt ("I think", "maybe" when real).
- **Reading taste.** Their vocabulary is a voice choice. Where they spent words is a priority choice. What they left out is a scope choice. Match all three.
- **Portability test.** If a sentence could move unchanged to another person, company, or product, cut it or ground it in a fact, number, or consequence.
- **Active voice, human subjects.** "The team shipped it Tuesday", not "The decision emerged." Objects don't do human verbs.
- **Show, don't tell.** Let facts and results carry the weight. Don't tell the reader why a point matters.
- **Don't re-explain.** Skip textbook definitions the reader already knows.
- **Cut in proportion.** Cut as much as the slop, no more. Don't compress character out.
- **Fix real tangles only.** Keep clear spoken cadence, fragments, and changes in pace.

## Words to cut

**Banned AI words** (remove or swap): delve, foster, leverage, utilize, facilitate, encompass, empower, streamline, robust, seamless, powerful, innovative, cutting-edge, paradigm shift, game changer, "this is huge", "this changes everything", tapestry, realm, beacon, multifaceted, meticulous, intricate, paramount, transformative, elevate, embark, supercharge, harness, ever-evolving, unlock.

Replace a vague adjective with the fact it stood for: `innovative` → what it does that others don't; `robust` → the scale or failure it handles; `seamless` → the real setup steps or time. No fact? Write `[NEED: ...]`.

**Empty adverbs and filler** (cut unless they carry real voice): just, literally, honestly, simply, actually, truly, very, really, basically, fundamentally, importantly, crucially, inherently, inevitably, "at the end of the day", "when it comes to", "at its core", "in today's world", "in the age of", "the reality is", "the truth is", "in terms of", "with regard to", "going forward", "in this article", "let's dive in".

**Direct swaps** and more: see `word-swaps.md`.

## Phrases and tone tells

| Tell | Examples | Fix |
|---|---|---|
| Puffery | "stands as a testament", "plays a vital role", "marks a pivotal moment", "rich tapestry", "nestled in the heart of", "lasting legacy" | Replace with a specific fact |
| Metadiscourse | "it's important to note", "the key point is", "as you can see", "this distinction matters", "that last part matters more than it sounds", extra "in other words" | Delete; state the fact |
| Throat-clearing, faux insight | "Here's the thing", "Let me be clear", "I'll be honest", "The uncomfortable truth is", "What most people get wrong", "Here's what nobody tells you" | Delete; open with the claim |
| Stock openers | "In today's fast-paced world", "Whether you're X or Y", "Say goodbye to", "X, reimagined", "Unlock the power of", "Welcome to" | Open with the problem or fact |
| Colon reveal | "The best part: it learns." | Write a plain sentence. Colons are for lists, labels, quotes |
| Self-answered question | "The result? 3x faster." "What if I told you..." "Think about it:" "Plot twist:" | Delete the question, keep the answer |
| -ing tail | "..., highlighting the team's commitment" / "..., ensuring nothing slips" | End at the claim; give the real result its own sentence |
| Trailing pile-on | "...the data you have, no exports, no spreadsheets." | End at the claim |
| Vague attribution | "experts believe", "studies show", "critics argue", "many say" | Name the source or drop it |
| Synonym cycling | "The agent reviews... The assistant scores... The tool suggests..." | Repeat the clear noun or merge |
| Stiff linkers | moreover, furthermore, in addition, on the other hand | Cut or use "and", "but", "so" |
| Fake-strong verbs | "serves as a hub for", "boasts" | "is", "has" |
| False range | "from startups to enterprises" with no real scale | Name the actual group |
| Formula challenges | "Despite its strengths, X faces challenges..." | Name the real limit with an example |
| Summary ending | "In summary", "In conclusion", "Ultimately", "Overall", a recap paragraph | End on the clearest point or next step |
| Fake kicker | Cute metaphor, aphorism, or mic-drop last line | **Delete it.** Don't write a better one |
| Chatbot residue | "I hope this helps", "let me know", "would you like...", hedges ("tends to", "appears to", "seems to"), "as of [date]", "based on available information" | Delete |

## Contrast constructions

One of the strongest AI tells. Search every paragraph for:
- "This isn't about X, it's about Y" / "It's not X, it's Y" / "It's not just X but Y" / "It wasn't X, it was Y"
- "The problem isn't X, it's Y" / "Not because X. Because Y."
- "Rather than X, focus on Y" / "Instead of X, consider Y" / "but rather"
- "Not a X. Not a Y. A Z." and "No X, no Y, no Z" (negation lists)
- "X doesn't matter as much as Y"

**Fix:** state Y directly, with the reason. "The eval matters more than the model." For a negation list, say what does happen.

**Allowed:** a reframe with 2 to 3+ sentences of real content (steps, numbers, a story) between the negative and the positive. "but rather" is never allowed.

## Structure, rhythm, and format

- No five-paragraph essay shape (thesis up top, restated at the end).
- No robotic symmetry: same paragraph shapes, "X. And Y. And Z.", "That's it. That's the whole thing."
- At most **one fragment and one list of three per section.** A three-item list needs a fact behind each item.
- Em dashes: none in short copy; 1 to 2 in long copy, only when they beat a comma or period.
- Headings in sentence case. Don't repeat the heading in the first line. No heading over a two-sentence section.
- Bold is rare. No emoji in headings.
- Use prose when 2 to 3 sentences read better than bullets.
- Quote marks consistent (straight quotes in Markdown).
- Sentence case after a colon, unless a name, title, or code needs a capital.

## Leave alone

- FAQ questions and a reader's own question.
- One real absence near a CTA ("No card required").
- Real three-feature lists and CTA microcopy.
- Trailing clauses that add a new fact ("Imports run nightly, keeping your existing IDs").
- Strong human lines, even if rough.

## Example

**Before:**
> The factory stands as a testament to industrial heritage, serving as a vital part of the community's rich history. It's important to note that the facility played a significant role in regional development. Moreover, the expansion efforts showcased the company's commitment to growth. In conclusion, this historic site continues to captivate visitors with its lasting legacy.

**After:**
> The 1847 factory employed 200 workers and made 50,000 units a year. Output doubled after the 1852 expansion added steam machinery. Workers formed the first union in 1891 after a run of wage disputes.

(The facts in "After" must come from the writer. If they are missing, cut the empty lines and flag `[NEED: dates, numbers]`.)
