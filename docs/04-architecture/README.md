# 04 · Architecture

The design of the copilot, from the first agent graph to the integrated, deployable system. Includes the AI engineering design (prompts, tools, RAG) and every architecture decision record (ADR).

**Sprints 2–4** · **Owner:** Solution Architect · **Contributors:** AI Builder (agent, tools, RAG), Platform and DevOps (deployment view) · **Reviewer:** a different role

## Documents expected

| File | Increment | Contents |
|------|-----------|----------|
| `01-architecture-diagram.md` | 2.9 | Mermaid diagram in which every box maps to a service or tool. AWS component map. |
| `02-agent-graph-and-state.md` | 2.6, 2.8 | Nodes (intake, classify, extract, retrieve SOP, lookup, propose, approve, act, log). Typed state, checkpointer, step budget, clean termination, human-approval interrupt. |
| `03-triage-and-prompts.md` | 2.1 | Triage JSON schema (break type, severity, missing fields, next step, confidence), retry on invalid output, prompt catalogue |
| `04-tools-and-mcp.md` | 2.2, 2.7, 3.2 | Tool catalogue. `get_trade` and `get_ssi` as read-only MCP servers. Lambda tool through AgentCore Gateway. |
| `05-rag-design.md` | 2.3, 2.4 | SOP ingestion, chunking and metadata. Knowledge Base setup and vector store choice. KB vs LangChain comparison. Citation rules. |
| `06-failure-handling.md` | 2.9 | Model timeout, tool error, empty retrieval, step budget exceeded. Guardrails and memory choices. |
| `07-integration-design.md` | 3.3, 3.4 | API Gateway, Step Functions, EventBridge/SQS with DLQ. Legacy options paper (batch file, events or RPA) and the batch file interface spec. |
| `08-data-flow-walkthrough.md` | Sprint 3 | One break, step by step: data, classification, storage, encryption, logging and redaction |
| `09-scaling-and-fallback.md` | Sprint 4 | Load profile, quotas, fallback model, degraded modes, pilot-to-scale changes |
| `ADR-NNN-*.md` | 1.8 onward | One per decision: context, options, decision, consequences. For example ADR-001 solution option, ADR-002 vector store, ADR-003 legacy integration pattern, ADR-004 IaC tool. |

A reference end-state architecture and agent graph are in Appendix A of the brief. Teams must derive their own.

## Done when
- **Sprint 2:** the architecture diagram and the AWS component map are reviewed by the mentor, and they match what was built.
- **Sprint 3:** integration with at least one enterprise system or mock is designed and tested, with a recorded legacy decision.
