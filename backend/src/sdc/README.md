# backend/src/sdc/

The Settlement Desk Copilot package. This is the brief's `src/sdc/` (section 4, Engineering conventions), placed inside the `backend/` uv project.

| Module | Contents | Status in the skeleton | Increments |
|--------|----------|------------------------|------------|
| `domain/` | `models.py`: break types, Break, Trade, SSI, TriageResult, Proposal, ApprovalDecision, CaseView | Done | 2.1 |
| `llm/` | `client.py`: `LLMClient` protocol, `BedrockConverseClient` (JSON + retry + token logging), `FakeLLM` (offline) | Bedrock client untested against AWS | 1.0, 2.1 |
| `agent/` | `graph.py` (LangGraph, checkpointer, step budget), `state.py` (typed state), `deps.py` (injected deps), `prompts.py`, `nodes/` (intake, classify, extract, retrieve_sop, lookup, propose, approve, act, escalate, log) | Runs end to end on mocks | 2.6, 2.8 |
| `tools.py` | `get_trade`, `get_ssi`: read-only lookups shared by the agent and the MCP servers (SSI account masked) | Done (local) | 2.2 |
| `mocks/` | `stores.py`: in-process stand-ins for the mock trade and SSI REST apps, reading `data/sample/` | Replace with HTTP clients | 2.7 |
| `mcp_servers/` | `trade_lookup/`, `ssi_lookup/`: read-only MCP servers (`python -m sdc.mcp_servers.trade_lookup`) | Agent not yet calling them via MCP | 2.7, 3.2 |
| `rag/` | `ingest.py` (SOP section chunks with citation metadata), `retriever.py` (local keyword retriever, Bedrock KB retriever) | KB ingestion TODO | 2.3, 2.4 |
| `integrations/` | `settlement_batch.py` (batch file out, response file back), `outbox.py` (approved messages) | Local folders; S3 TODO | 3.3, 3.4 |
| `guardrails/` | `redaction.py`: account masking, prompt-injection screen; Bedrock Guardrails placeholder | Local only | 3.6, 3.7 |
| `observability/` | `tracing.py`: redacting logger; Langfuse placeholder | Langfuse TODO | 4.3 |
| `services/`, `api/` | `break_service.py` (repository + agent runner), FastAPI routes for the ops console | Done | 2.8, 3.3 |

Search for `TODO(Increment` to find the next pieces of work. Design docs for these modules are in [../../../docs/04-architecture/](../../../docs/04-architecture/).

## Safety invariants (keep these true)

- `approve` interrupts the graph before any outbound message or write. `act` refuses to run without an approve or edit decision. Target: unapproved writes = 0.
- Account numbers are masked when breaks are loaded, in tool outputs, in drafts and in every log line.
- Text in counterparty emails is untrusted. Injection markers send the break to `escalate`.
