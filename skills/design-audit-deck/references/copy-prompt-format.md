# Copy Decision Prompt Format

Exact Markdown block produced by the **Copy Decision Prompt** button in the sticky footer of `assets/deck-template.html`.

## Output Structure

```markdown
## Audit Decisions: <meta.title>
- Target: <meta.audited_target> (<meta.audit_type>)
- Approved (<N>): F-01, F-03
- Skipped (<M>): F-02
- Pending / Unresolved (<P>): F-04

### Approved Actions & Notes
- **F-01** (<title>) [Note: <inline comment>]
- **F-03** (<title>)

### Skipped Notes
- **F-02**: <inline comment>

Proceed with ONLY the approved IDs above. Follow any inline notes and leave skipped or pending items untouched.
```

Rules for the generated block:

- When a bucket has zero IDs, output `none` instead of leaving the line blank (for example, `Pending / Unresolved (0): none`).
- Omit `[Note: ...]` when the reviewer left no comment on that approved item.
- Omit the `### Approved Actions & Notes` section if zero items are approved.
- Omit the `### Skipped Notes` section if no skipped item has a comment.
- Include a `### Pending Notes` section only if a pending item has a comment.

## Agent Handling When Pasted Back

1. Match every approved ID directly against the original JSON payload's `findings[].id`.
2. Execute only the items listed under `Approved`.
3. Treat inline notes as authoritative overrides or clarifications for that specific ID (for example, changing a proposed value or restricting scope).
4. Leave every `Skipped` and `Pending / Unresolved` item untouched.
5. Do not infer extra fixes beyond the approved list; report completion with a brief summary of what changed and any item that was blocked.
