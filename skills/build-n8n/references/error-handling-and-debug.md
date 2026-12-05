# n8n Error Handling, Credentials & Debugging Protocol

## Error Handling

### API-Shaped Workflows (Webhook + Respond to Webhook)
Every fallible node needs **both**:
1. `onError: 'continueErrorOutput'` in node config
2. `output(1)` wired to an error handler ending at `Respond to Webhook` (hanging error branches cause caller timeouts; map 4xx for caller errors, 5xx for server faults, never 200 on error).

### Transient Failures (`retryOnFail`)
Set on every network-calling node (HTTP Request, Slack, Gmail, OpenAI, DB) to absorb transient 429s:
```ts
{ retryOnFail: true, maxTries: 3, waitBetweenTries: 5000 }
```

### Unattended Workflows & Error Log Template
Configure a workflow-level Error Workflow in n8n Settings to catch timeouts and crashes between nodes. Format error logs uniformly:
```javascript
const error = $input.first().json;
return [{
  json: {
    workflow_name: "{{ $workflow.name }}",
    node_name: "{{ $node.name }}",
    error_type: "data_quality | api_failure | schema_mismatch | rate_limit | auth | unknown",
    error_message: error.message || JSON.stringify(error),
    input_data: error,
    timestamp: new Date().toISOString(),
    severity: "error"
  }
}];
```
**Feedback thresholds:** log records in/processed/failed/duration; same `workflow + node + error_type` 3+ times in 7 days triggers an audit; success rate < 80% or 4+ recurring errors → halt + alert.

---

## Credentials

1. **Never put secrets in text fields or Code nodes.** Always bind via n8n's credential system.
2. **List then bind by ID:** call `list_credentials({type})` before configuring auth nodes. Bind with 2-arg `newCredential('Label', 'credId')` — 1-arg `newCredential('Label')` picks the most recently edited credential of that type and fails silently when multiple exist.
3. Credential creation happens in the n8n UI (MCP cannot create credentials); tell the user the exact credential type and clear label (`Service_Prod`, `CRM_Main`, `Mailer_Prod`).
4. If a user pastes a secret in chat, bind via credential and tell them to rotate the leaked token immediately.

---

## Debugging Protocol

80% of failures come from: (1) parameter misconfiguration, (2) upstream `$json.x` stripped by an intermediate node (`Aggregate`, `Code`, HTTP-binary), (3) misconnected paths in `connections`, or (4) lost item context after `Aggregate`/`executeOnce`.

**Step-by-step:**
1. Clarify expected vs. actual behavior and exact error message.
2. `get_execution({ id })` — inspect failing node, input payload, and error.
3. `get_workflow_details({ id })` — verify current state and `connections`.
4. `get_node_types([{ name, resource, operation }])` — compare schema vs. configured params.
5. `test_workflow` with pinned data to isolate workflow bugs from bad inputs.
6. Check n8n instance version drift if steps 1–5 are clean. Never dismiss a user's bug report before inspecting.
