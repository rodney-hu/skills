# Skill Audit Rubric

Grade every applicable check as `PASS` or `FAIL` with evidence (file path, line number, or quoted text). No evidence means `FAIL`.

The linter pre-checks part of this rubric: `A1` (`F3-trigger`, `F3-boundary`, `F3-voice`), `C2` (`C2-routes`), `C3` (`S2`), `C4` (`X2`, `--all` runs only), `D2` (`D2-dated`), `D3` portability (`H2`). Start from its output and confirm with judgment; don't re-derive by hand.

## 1. Trigger & Scope Precision (`A1`–`A3`)

- **`A1` Clear trigger & boundary:** `description` is written in third person, states concrete trigger phrases/scenarios ("Use when..."), and names at least one clear out-of-scope boundary ("not for...").
- **`A2` No sibling overlap:** When auditing a library (or when sibling skills exist), the skill's triggers do not collide ambiguously with another skill in the same domain.
- **`A3` Single responsibility:** The skill owns one cohesive job. If it combines two unrelated workflows that trigger separately, flag it for splitting.

## 2. Progressive Disclosure & Lean Context (`B1`–`B3`)

- **`B1` Lean `SKILL.md` body:** `SKILL.md` holds routing, workflow, rules, and output contract only. Heavy schemas, long templates, or worked examples (>20 lines) live in `references/` or `assets/`.
- **`B2` Conditional routing:** Every file in `references/` is loaded conditionally via a Route table or explicit branch instruction, not dumped unconditionally at the top unless truly required for every single run.
- **`B3` Run vs. Read split:** Deterministic checks (line counts, JSON/schema validation, regex checks, banned-word scans) are offloaded to `scripts/` when repeated or error-prone, rather than left to LLM estimation.

## 3. Logic & Connection Integrity (`C1`–`C4`)

- **`C1` Intake -> Steps wiring:** Every input listed in Intake is actually used in Steps or Route. No unused inputs, and no hidden inputs required mid-workflow that Intake never gathered.
- **`C2` Route -> Output wiring:** Every mode or branch in Route maps to an existing reference/step and a matching Output shape.
- **`C3` Binary Done-when:** The skill ends with an observable, binary `Done when` condition (not vague phrases like "looks good" or "high quality").
- **`C4` Real handoffs:** Every skill named in `Not for` or `Pairs with` exists (or is clearly labeled as generic/optional).

## 4. Fluff, Duplication & Portability (`D1`–`D3`)

- **`D1` Zero rule duplication:** Global rules (e.g. root `AGENTS.md` / `CLAUDE.md` writing or git rules) and sibling-skill standards are referenced, not copy-pasted.
- **`D2` Actionable prose:** Instructions use direct imperatives. Cut motivational preamble, repeated headings, and filler paragraphs that do not change agent behavior.
- **`D3` Clean boundaries & evals:** Public skills contain zero private paths, personal identifiers, or secrets. Complex skills include `evals/evals.json` with realistic prompts and binary assertions.
