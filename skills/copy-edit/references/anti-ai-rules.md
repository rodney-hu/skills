# Anti-AI & Anti-Slop Writing Rules

Rewrite text so it reads like a confident, specific, naturally voiced human wrote it — or audit a draft for AI slop patterns without rewriting. Strip robotic patterns without flattening distinctive human voice into generic polished prose.

---

## Two Workflows

### 1. Edit / Humanize (Default)
1. Read the full text first. Note audience, purpose, and the writer's real voice (vocabulary, cadence, bluntness, humor, uncertainty, digressions).
2. If the user provides a **writing sample**, match its sentence length, word choice, punctuation, openings, and transitions — the sample overrides mechanical style defaults below.
3. Make the **minimum effective edit**: fix AI patterns, bloat, and unclear passages; leave strong human sentences alone.
4. Self-check against `references/slop-eval.md` before finishing.
5. Deliver in this order:
   1. **The rewritten text** — clean, ready to copy.
   2. **What changed** — specific edits and why, grouped by rule category (referencing removed phrases and replacements).

### 2. Detect-Only Slop Audit
When asked whether writing reads as AI, or to audit/scan/flag a draft without rewriting:
1. Name each pattern from this guide that appears.
2. Quote the exact offending line.
3. Give the fix in a few words.
4. **Do not** rewrite the full draft, invent a percentage AI score, or claim whether AI wrote it. Offer to edit the draft afterward.

If the user has not provided text, ask them to paste it.

---

## Core Editing Principles

- **Preserve the writer's real voice.** Keep personal vocabulary, spoken rhythm, bluntness, humor, and honest self-awareness (`"I think"`, `"maybe"` when authentic). Never polish every paragraph into identical corporate smoothness.
- **Portability test.** If a sentence could move unchanged to another person, company, country, or product, it is filler. Cut it or ground it in a specific fact, number, mechanism, or consequence.
- **Active voice & human subjects.** `"The team shipped it Tuesday"` beats `"The decision emerged."` Never let inanimate objects do human verbs.
- **Show, don't tell.** Let facts, actions, and consequences carry emphasis instead of telling the reader why a point matters.
- **Don't re-explain what the reader already knows.** Trust audience context; skip basic textbook definitions unless writing for beginners.
- **Keep real meaning.** Never invent stats, examples, quotes, or opinions. Ask if a source or claim is missing.

---

## Words & Phrases to Cut

### Banned AI Vocabulary (Remove on Sight)
`delve`, `foster`, `leverage` (→ `uses`), `utilize` (→ `used`), `facilitate` (→ `enables`/`allows`), `encompass` (→ `includes`), `empower`, `streamline`, `robust`, `cutting-edge`, `paradigm shift`, `game changer`, `this is huge`, `this changes everything`, `tapestry`, `realm`, `beacon`, `multifaceted`, `meticulous`, `intricate`, `paramount`, `transformative`, `elevate`, `embark`, `supercharge`, `harness`, `ever-evolving`.

### Direct Word Substitutions
- `"leverages"` → `"uses"`
- `"encompasses"` → `"includes"`
- `"facilitates"` → `"enables"` or `"allows"`
- `"utilized"` → `"used"`
- `"commenced"` → `"began"` or `"started"`
- `"subsequent to"` → `"after"`
- `"prior to"` → `"before"`
- `"in order to"` → `"to"`
- `"serves to"` → `"helps"` (or omit)

### Often-Empty Adverbs & Phrases
Cut unless carrying genuine voice or contrast: `just`, `literally`, `honestly`, `simply`, `actually`, `truly`, `fundamentally`, `importantly`, `crucially`, `inherently`, `inevitably`, `it's worth noting`, `it's important to note`, `at the end of the day`, `when it comes to`, `at its core`, `in today's world`, `in the age of`, `in the world of`, `the reality is`, `the truth is`, `in terms of`, `with regard to`, `going forward`, `in this article`, `let's dive in`.

---

## Language & Tone Tells

### Promotional and puffery phrases
Remove on sight: `"stands as / serves as / is a testament"`, `"marks a pivotal moment"`, `"plays a vital/significant role"`, `"solidifies its position"`, `"continues to captivate"`, `"leaves a lasting impact"`, `"rich cultural heritage/tapestry"`, `"nestled in the heart of"`, `"breathtaking"`, `"must-visit"`, `"stunning natural beauty"`, `"enduring/lasting legacy"`. Replace with specific facts.

### Editorializing & interpretive metadiscourse
Remove: `"it's important to note/remember/consider"`, `"no discussion would be complete without"`, `"that last part matters more than it sounds"`, `"the key point is"`, `"as you can see"`, `"this distinction matters"`, and redundant `"in other words"`. Present facts directly.

### Throat-clearing & faux-insight setups
Cut: `"Here's the thing,"` `"Let me be clear,"` `"I'll be honest,"` `"The uncomfortable truth is,"` `"This is the part most people skip,"` `"What most people get wrong,"` `"Here's what nobody tells you,"` `"The part everyone misses."` State the claim directly.

### Colon reveals
Cut fake-drama colon patterns (`"The detail that makes it work: a separate agent grades it."` / `"The best part: it learns."`). Rewrite as a plain sentence. Use colons for lists, labels, and quotes; use sentence case after a colon unless grammar, a proper noun, a title, or code requires otherwise.

### Overused conjunctions & synonym cycling
- Stop leaning on `"moreover"`, `"furthermore"`, `"in addition"`, `"on the other hand"`.
- Don't rotate synonyms for style (`"The agent reviews... The assistant scores... The tool suggests..."`). Repeat the clear noun or merge the actions.

### Fake-strong verbs
Prefer `is` and `has` when clearer than `"serves as a centralized hub for"` or `"boasts"`.

### Section summaries & fake-profound kickers
- Never close with `"In summary"`, `"In conclusion"`, `"Ultimately"`, `"Overall"`, or a restatement paragraph.
- **Delete fake-profound kickers** (cute metaphors, aphorisms, mic-drop closer lines) instead of rewriting them into better metaphors. End on the clearest concrete point or next action.

### Formulaic challenge sections
Avoid `"Despite its [positive aspects], [subject] faces challenges..."` followed by vague speculation. Integrate real constraints with concrete examples.

---

## Analytical Writing Tells

### Vague `-ing` follow-ons
Cut trailing present-participle commentary (`"highlighting"`, `"underscoring"`, `"reflecting"`, `"showcasing"`). State the concrete result instead.
- Before: `"The launch adds file search, highlighting the team's commitment to better workflows."`
- After: `"The launch adds file search, so users can find old drafts without leaving the editor."`

### Vague attributions & arguing with no one
Cut `"industry reports"`, `"observers note"`, `"critics argue"`, `"many argue"`, `"experts believe"`, `"studies show"`. Either name the real source or drop the phantom debate.

### False ranges
Don't use `"from...to..."` unless describing an actual scale or range.

---

## Contrast Constructions (Delete on Sight)

One of the strongest AI tells. Search every paragraph for:
- `"This isn't about X — it's about Y"` / `"This isn't about X; it's about Y"`
- `"It's not X, it's Y"` / `"It's not just X but Y"` / `"It wasn't X, it was Y"`
- `"The problem/question/issue isn't X — it's Y"`
- `"Rather than X, focus on Y"` / `"Instead of X, consider Y"`
- `"Not a X. Not a Y. A Z."` (negative listing)
- `"X doesn't matter as much as Y"` / `"X fails where Y succeeds"` / `"but rather"`

### Replacement: Direct positive assertions
State Y directly: `"The eval matters more than the model."`

### Exception: Spaced reframes
Contrast is allowed if you separate the negative and positive with **2–3+ sentences of expansion content** (tips, stats, steps, examples, or personal stories).

### Contrast verification checklist
- No direct `"This isn't X — it's Y"` or `"Not X. Not Y. Z."` constructions
- No `"rather than"` or `"instead of"` without a 2–3+ sentence expansion buffer
- No `"but rather"` anywhere
- Each concept stands positively on its own

---

## Structure, Rhythm & Formatting Tells

- **Avoid five-paragraph essay shape** — don't open with a thesis and close by restating it.
- **Avoid robotic symmetry & dramatic fragmentation** — no identical paragraph shapes, no `"X. And Y. And Z."` or `"That's it. That's the whole thing."`
- **Avoid rule-of-three bundles** (`"fast, reliable, and secure"`) unless concrete facts back each item.
- **Rhetorical setups** — cut `"What if I told you..."`, `"Think about it:"`, `"Plot twist:"`, and self-answered `"Question? Answer."` pairs.
- **Sentence-case headings** — never Title Case; don't repeat the heading verbatim in the first sentence; no headers over two-sentence sections.
- **Boldface & emoji** — keep bold rare (never bold every key phrase); remove decorative emojis in headings.
- **Lists vs. prose** — use flowing paragraphs when 2–3 sentences read better than bullet lists.
- **Em-dashes (`—`)** — none in short copy; at most 1–2 in long drafts only when they beat commas, periods, or parentheses.
- **Quotation marks** — match straight `"` or curly `“ ”` consistently (prefer straight quotes in markdown/technical text).
- **Zero chatbot residue** — strip `"I hope this helps"`, `"let me know"`, `"would you like..."`, unasked letter salutations, hedging (`"tends to"`, `"appears to"`, `"seems to"`), and knowledge disclaimers (`"as of [date]"`, `"based on available information"`).

---

## Reference Example

**AI-flavored input:**
> The factory stands as a testament to industrial heritage, serving as a vital part of the community's rich history. It's important to note that the facility played a significant role in regional development. Moreover, the expansion efforts showcased the company's commitment to growth. In conclusion, this historic site continues to captivate visitors with its lasting legacy.

**Human rewrite:**
> The 1847 factory employed 200 workers and produced 50,000 units annually. Production doubled after the 1852 expansion, when the company added steam-powered machinery. Workers organized the first union in 1891 following a series of wage disputes.
