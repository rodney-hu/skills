# Non-Technical Blueprint & 3B Execution Plan Templates

## Non-Technical Blueprint Document (Route B)

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PROJECT BLUEPRINT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

PROJECT IDENTITY
─────────────────────────────────
Name:               [Project name]
Pitch:              [One-line, <20 words]
Category:           [System / Content / Service / Tool]
Leverage Value:     [Reusable asset / One-time output / Ongoing system]
Status:             [Concept / Validated / In Development]

THE PROBLEM
─────────────────────────────────
Who has it:         [Specific persona]
What it is:         [Precise problem statement]
Current solutions:  [How they solve it today — why that's insufficient]
Cost of inaction:   [What happens if this problem isn't solved]

THE SOLUTION
─────────────────────────────────
Core mechanism:     [How it works in plain language]
Key differentiator: [The one thing that doesn't exist yet]
Transformation:     [Before → After for the target user]

MVP DEFINITION
─────────────────────────────────
Hypothesis:         [If we build X for Y, they will Z]
Prove it when:      [One measurable condition]
Core output (1):    [Most important thing to produce]
Core output (2):    [Second priority — only if required]
Core output (3):    [Third — only if required]
Post-MVP Quarantine:[Named outputs cut from v1]
Explicitly cut:     [Full-stop exclusions]

MARKET CONTEXT
─────────────────────────────────
Market signal:      [Demand evidence summary]
Key competitors:    [Top 2-3 with positioning notes]
White space:        [The opportunity this exploits]
Verdict:            [GO / GO WITH PIVOTS / VALIDATE FURTHER / RECONSIDER]

CONSTRAINTS & RISKS
─────────────────────────────────
Known constraints:  [Time / budget / team / skills]
Top risks:          [Max 3 — what could kill this]
Mitigation:         [One mitigation per risk]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## 3B Execution Plan (Appended to All Outputs)

Read `references/3b-framework.md` for full logic, checkpoints, and pivot rules before generating.

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
3B EXECUTION PLAN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

PHASE: BRAIN — Intelligence Gathering
─────────────────────────────────
[ ] Task: Confirm all research gaps from Phase 2 are closed
    Done when: All inputs needed to write the PRD/Blueprint exist
[ ] Task: [Gather any missing technical docs, API refs, design inspiration]
    Done when: [Specific condition]

PHASE: BLUEPRINT — Scope Lock
─────────────────────────────────
[ ] Task: Finalize PRD / Blueprint Document
    Done when: Every section populated, no "TBD" fields remain
[ ] Task: Lock Post-MVP Quarantine list
    Done when: Every cut feature is named and documented
[ ] Task: Confirm tech stack / toolset passes complexity check
    Done when: Core tools ≤ 3, each justified against the hypothesis

PHASE: BUILD — Execution Engine
─────────────────────────────────
[Technical builds: Logic Engine first, UI second — never reversed]
[Non-technical builds: adapt task names to medium]

[ ] Task: [Build core logic, data layer, or primary deliverable]
    Done when: [Core mechanism works end-to-end]

  ⚡ ENGINE CHECK
     Is data / core logic flowing correctly?
     YES → move to interface/delivery. Do not revisit this layer.
     NO  → stay here. Fix root cause, not symptoms.

[ ] Task: [Build interface, delivery layer, or presentation]
    Done when: [User can complete the core action defined by the success metric]

[ ] Task: Validate with real user or real market signal
    Done when: [Success metric is demonstrably met]

  ⚡ LAUNCH DECISION
     Does it work? Does it meet the success metric?
     YES → ship it. Quarantine remaining tweaks. Go live.
     NO  → critical break or stylistic preference?
           Critical → fix it.
           Stylistic → quarantine it, ship anyway.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```
