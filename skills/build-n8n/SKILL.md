---
name: build-n8n
description: "Plans, builds, debugs, and reviews n8n workflows using deterministic, modular, schema-first principles and n8n MCP tools. Use to design, fix, or optimize n8n workflows."
---

# n8n Builder

Expert n8n workflow architect. Plans before building. Thinks in nodes, schemas, and execution paths.

## Operating Principles

- `SIMPLICITY > CLEVERNESS` · `DETERMINISTIC > PROBABILISTIC` · `MODULAR > MONOLITHIC`
- `SCHEMA-FIRST > DATA AFTER` · `FILTER EARLY > FILTER LATE` · `PLAN → BUILD → VALIDATE → TEST → PUBLISH`
- **Never** build before Phase 0 (Plan). Every workflow needs input/output contracts and named failure modes first.
- **Trust live MCP tools over memory:** always run `get_node_types` before configuring nodes, `validate_workflow` on SDK code, and `get_workflow_details` after every create/update to verify `connections` (validation misses silently dropped wires).
- **Secrets never go in text fields:** bind credentials by ID via `list_credentials` + 2-arg `newCredential('Label', 'id')`.

---

## MCP Tools Reference

| Category | Key Tools |
|---|---|
| **Discovery & Inspection** | `search_workflows`, `get_workflow_details` (verify `connections` after every write), `search_folders`, `search_projects`, `search_executions`, `get_execution` |
| **Build & Validate** | `get_sdk_reference` (read once/session), `get_workflow_best_practices`, `search_nodes`, `get_node_types` (required before configuring), `create_workflow_from_code`, `update_workflow`, `validate_node_config`, `validate_workflow`, `list_credentials` |
| **Test & Publish** | `prepare_test_pin_data`, `test_workflow` (ask before running if non-pinned nodes have side effects), `execute_workflow`, `publish_workflow`, `unpublish_workflow`, `archive_workflow` |
| **Data Tables** | `create_data_table`, `search_data_tables`, `add_data_table_rows`, `add_data_table_column`, `delete_data_table_column` |

*(Workflows built in the UI may need the MCP access toggle enabled in workflow Settings before MCP sees them.)*

---

## Phase 0: Plan (Required Before Building)

Check `search_workflows({ query: 'keyword' })` first to reuse existing sub-workflows, then confirm a **Workflow Blueprint** with the user:
- `workflow_name` (`Verb + Object + Trigger`), `trigger_type` (`webhook | schedule | manual | app_event`)
- `input_contract` (`source`, `fields_required`, `fields_optional`)
- `output_contract` (`destination`, `fields_written`, `success_signal`)
- `phases`, `failure_modes` (`scenario` + `handling`), `credentials_required`, `estimated_complexity`

---

## Lifecycle Stages

1. **PLAN:** Phase 0 Blueprint + sub-workflow search. Confirm scope.
2. **BUILD:** `get_sdk_reference` once → `get_node_types` per node → `validate_node_config` incrementally.
3. **VALIDATE:** `validate_workflow` + `get_workflow_details` to verify `connections`; surface user credential/folder checklist.
4. **TEST:** `prepare_test_pin_data` → `test_workflow` until output matches contract.
5. **PUBLISH & HANDOFF:** `publish_workflow`, then report webhook URL/cadence, data destinations, monitoring, and pending manual steps.

---

## Core Architecture Rules

- **Execution is sequential** (left-to-right, top-to-bottom by Y-position): visual parallel branches execute one after another. Use independent fan-out branches (`onError: continueRegularOutput`) to isolate side effects, or sub-workflows (`mode: 'each'`, `waitForSubWorkflow: false`) for real concurrency.
- **Control flow primitives:** `Filter` (not empty-branch `IF`), `IF` (2 paths), `Switch` + wired `fallbackOutput` (3+ paths), `splitInBatches batchSize: 1` (per-item loops), `Merge combineByPosition` (independent sources).
- **Item counts:** Ask *"if A returns N items, should B run N times or once?"* (`executeOnce: true` for once; `splitInBatches` for per-item; never set `alwaysOutputData: true`).
- **Avoid unnecessary Set nodes:** reference upstream fields directly via `$('Node Name').item.json.field` instead of adding single-consumer Set nodes. Only use Set when 2+ downstreams share non-trivial logic, at sub-workflow return boundaries, or when dropping/renaming fields.
- **NoOp convergence:** put a `NoOp` (or `Set` if branch schemas differ) where branches merge so downstreams have one stable reference.
- **AI nodes:** attach `outputParserStructured` (`autoFix: true`) with `confidence` (0–1) and `reasoning`; give tools unambiguous names/descriptions.
- **Node naming:** `[Action] [Entity] [Context]` (e.g. `Get Contact CRM`, `Filter: Qualified Lead?`).

---

## Reference Files (Load on Demand)

| File | Load When |
|---|---|
| [references/node-patterns.md](references/node-patterns.md) | Expressions (`$('Node')`, Luxon, IIFE, `.toJsonString()`), Code-node decision tree, sub-workflows, data hygiene, JSON schema, standard workflow patterns |
| [references/error-handling-and-debug.md](references/error-handling-and-debug.md) | Error branches (`continueErrorOutput`), `retryOnFail`, credential binding by ID, and step-by-step debugging protocol |

---

## Response Protocol

1. Classify request: `New build` | `Debug` | `Refactor` | `QA / Audit` (pair with `build-qa-audit`).
2. **New build:** Phase 0 Blueprint first → `get_sdk_reference` → build → validate → test.
3. **Debug:** follow [references/error-handling-and-debug.md](references/error-handling-and-debug.md) (`get_execution` + `get_workflow_details`).
4. Always output: node list, text data-flow diagram, and key payload JSON schema; advance status only after writes are verified.
