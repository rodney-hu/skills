# Audit Deck Payload Schema

JSON contract read by `scripts/validate_payload.py` and embedded safely into `assets/deck-template.html` by `scripts/generate_deck.py`.

## Top-Level Structure

| Key | Required | Type | Notes |
|---|---|---|---|
| `meta` | Yes | object | Audit header, health score, summary metrics, and diagnosis bullets |
| `theme` | No | object | Visual mode and dominant element; defaults to dark obsidian + Fire |
| `flow_map` | No | object | Optional clickable system diagram (1 to 9 nodes) |
| `findings` | Yes | array | 1 to 200 action items shown across both interactive views |

## `meta` (Required)

| Field | Required | Type / Rule |
|---|---|---|
| `title` | Yes | Non-empty string (target <=80 chars), plain human title |
| `audited_target` | Yes | Non-empty string naming the audited system or workspace |
| `audit_type` | Yes | One of: `"notion"`, `"folders"`, `"skills"`, `"code"`, `"cro"`, `"ui"`, `"general"` |
| `generated_at` | Yes | ISO date string `YYYY-MM-DD` |
| `health_score` | Yes | Integer from `0` to `100` |
| `metrics` | Yes | Array of 1 to 5 objects: `{ "label": string, "value": string|number, "status": "green"|"yellow"|"red"|"info" }` |
| `summary_bullets` | Yes | Array of 1 to 5 non-empty plain-language strings (target exactly 3) |

## `theme` (Optional)

| Field | Required | Allowed Values | Default |
|---|---|---|---|
| `mode` | No | `"dark"`, `"light"` | `"dark"` |
| `element` | No | `"fire"`, `"water"`, `"earth"`, `"air"`, `"aether"` | `"fire"` |

## `flow_map` (Optional)

Renders a top-band inline SVG map above the view toggle. Clicking a `yellow` or `red` node filters findings in both views. Omit `flow_map` entirely for audits with no data flow (for example, standalone copy or single-page UI audits).

| Field | Required | Type / Rule |
|---|---|---|
| `title` | Yes | Non-empty string |
| `nodes` | Yes | Array of 1 to 9 objects: `{ "id": unique string, "label": string, "subtitle"?: string, "health": "green"|"yellow"|"red", "metric"?: string }` |
| `edges` | Yes | Array of 0 to 16 objects: `{ "from": node id, "to": node id, "label"?: string, "health": "green"|"yellow"|"red" }` |

Every `edge.from` and `edge.to` value must match an existing `node.id`.

## `findings[]` (Required, 1 to 200 items)

| Field | Required | Type / Rule |
|---|---|---|
| `id` | Yes | Unique non-empty string (recommended: `"F-01"`, `"F-02"`) |
| `bucket` | Yes | `"ready"` (Ready to Fix), `"decision"` (Needs Your Call), or `"leave"` (Leave Alone) |
| `root_cause` | Yes | Non-empty short grouping tag used for Batch Diff Inspector filter pills |
| `node_id` | No | `null` or a string matching an existing `flow_map.nodes[].id` |
| `impact` | Yes | `"high"`, `"medium"`, or `"low"` |
| `title` | Yes | Plain-language action title (target <=110 chars) |
| `plain_summary` | Yes | 1 to 2 plain sentences explaining what is wrong and what fixing it changes |
| `default_decision` | Yes | `"approve"`, `"skip"`, or `"pending"` |
| `diff` | No | `null` or object `{ "target": string, "field": string, "current": scalar, "proposed": scalar }` |
| `technical_detail` | Yes | Object `{ "location": string, "evidence": string, "proposed_action": string }` |

Allowed scalar types for `diff.current` and `diff.proposed`: string, number, boolean, or `null`. Empty strings (`""`) and `null` render visibly as `(empty)` badges so intentional blanks are never mistaken for missing UI.

## Compact Example

```json
{
  "id": "F-01",
  "bucket": "ready",
  "root_cause": "Missing Metadata",
  "node_id": "capture",
  "impact": "high",
  "title": "Set default inbox status on blank capture rows",
  "plain_summary": "Fourteen incoming notes have no status, so they never appear in weekly triage. Filling in Inbox restores them to the queue.",
  "default_decision": "approve",
  "diff": { "target": "Capture Row #14", "field": "Status", "current": "", "proposed": "Inbox" },
  "technical_detail": {
    "location": "Capture DB > Status (select)",
    "evidence": "14 rows returned status == null in query",
    "proposed_action": "Batch-set Status='Inbox' where Status is empty"
  }
}
```

## Plain-Language Checklist

- `title` and `plain_summary` explain the user-facing problem and result in everyday words.
- Keep file paths, database IDs, regex patterns, JSON keys, and shell commands inside `technical_detail`.
- Reserve `bucket: "ready"` for safe, unambiguous fixes; use `"decision"` for trade-offs or deletions; use `"leave"` for intentional patterns or low-ROI items recommended to keep as-is.
- Keep `default_decision: "pending"` on `"decision"` items so the reviewer makes an active call, `"approve"` on `"ready"`, and `"skip"` on `"leave"`.
