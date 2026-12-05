# n8n Expressions, Data Hygiene & Workflow Patterns

## Expressions

### Reference by Node Name, Not `$json`
Use `$('Node Name').item.json.field` over `$json.field`. `$json` breaks when intermediate nodes are inserted, when `Aggregate` / `Code (Run for All)` clears item context, or when branches merge.

### Luxon for Dates (Not DateTime Node)
```ts
{{ DateTime.now().toISO() }}
{{ DateTime.fromISO($('Source').item.json.created_at).toFormat('yyyy-MM-dd') }}
{{ DateTime.now().minus({ days: 7 }).startOf('day').toISO() }}
{{ DateTime.fromISO($('Source').item.json.due).diffNow('days').days }}
```

### Method Chains, IIFE & JSON Serializers
```ts
// Filter + map + join
{{ $json.tags.filter(tag => tag.active).map(tag => tag.name).join(', ') }}

// Lookup across all items (set executeOnce: true only for full-dataset aggregation, not per-item lookup)
{{ $('Get Models').all().find(m => m.json.id === $json.modelId).json.modelName }}

// IIFE (~2ms in-process vs ~500ms Code node sandbox)
{{ (() => {
    const subtotal = $json.line_items.reduce((s, i) => s + i.price * i.qty, 0);
    return (subtotal * 1.08).toFixed(2);
})() }}
```
- **`.toJsonString()`** → compact JSON (use in AI prompts).
- **`JSON.stringify(value, null, 2)`** → pretty JSON (use in emails/Slack).
- **Non-string type wrapping:** prefix `={{ ... }}` (`'={{ 100 }}'`, `'={{ true }}'`, `'={{ ["a","b"] }}'`).
- **Defaults:** `{{ $json.user?.profile?.id ?? "anonymous" }}`, `{{ new Date().toISOString() }}`.

### Expression Anti-Patterns
| Anti-pattern | Fix |
|---|---|
| `$json.x` deep in multi-branch workflow | `$('Source Node').item.json.x` |
| DateTime node just to format dates | `DateTime.fromISO(...).toFormat('yyyy-MM-dd')` |
| Set node building email HTML | Inline HTML in the Email node body |
| `$json.foo.bar` without null guard | `$json.foo?.bar` |
| Merging branches with `$json` downstream | Insert NoOp convergence node, reference by name |

---

## Code Nodes Decision Tree

```
Need custom logic?
├── Single-field transform → Expression: {{ $json.foo.toUpperCase() }}
├── Multi-line, pure data shaping → IIFE expression in Edit Fields
├── Multi-source aggregation, external libs, stateful → Code node
└── Two separate transforms → Two nodes (Edit Fields → Edit Fields)
```
Rules: one transformation per Code node, default JavaScript, `$input.all()` for multi-item, `$input.first().json` for single-item.

---

## Sub-Workflows

Search first (`search_workflows({ query: 'Subworkflow' })`). Prefix reusable helpers `Subworkflow: <Verb Object>`. Extract when logic is shared across workflows, >5 nodes doing one job, or handles generic auth/retry/parsing/formatting. Use `Execute Workflow Trigger` with typed fields ("Define Below") and return parsed arrays/objects rather than stringified blobs.

---

## Data Hygiene & Standard Payload Schema

1. Trim whitespace, lowercase emails, strip special chars before writing.
2. Gate on required fields; cast types explicitly; deduplicate via lookup before create.
3. Store ISO 8601 timestamps and external IDs (never names alone).

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "required": ["id", "status", "source", "created_at"],
  "properties": {
    "id": { "type": "string" },
    "status": { "type": "string", "enum": ["new", "processing", "complete", "error"] },
    "source": { "type": "string" },
    "created_at": { "type": "string", "format": "date-time" },
    "metadata": { "type": "object" }
  }
}
```

## Standard Workflow Patterns

- **Pattern A (Trigger → Enrich → Store):** `[Trigger] → [Validate] → [Enrich API] → [Transform] → [Upsert] → [Log]` with `[Error Handler]` branches on API and Upsert.
- **Pattern B (Poll → Diff → Sync):** `[Schedule] → [Fetch Source] + [Fetch Dest] → [Merge: Compare Keys] → [Create | Update | Skip] → [Log]`.
- **Pattern C (Webhook → Route → Multi-Destination):** `[Webhook] → [Validate] → [Switch] → [Write A | Write B] → [Merge] → [Respond 200]`.
