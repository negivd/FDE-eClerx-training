# ADR-001: Solution option for the pilot

| Field | Value |
|-------|-------|
| Increment | 1.8 |
| Sprint | 1 |
| Owner (role / member) | Solution Architect / M2 Tejas Gangole (not available). Prepared by M1 |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Proposed (to be accepted at the Sprint 1 review / Sprint 2 planning) |
| Last updated | 2026-12-31 (cost figures from cost model v1.1) |

> Prepared by Vishwadeep Negi (M1) on behalf of the Solution Architect, as members were not available in Sprint 1.

## Context
Northbridge's desk handles about 1,200 breaks a day at about 22 minutes each (S). The pilot slice is SSI mismatch and missing or wrong allocation (48–55% of volume). The hard constraints are four-eyes on every outbound message and write, a batch-only Settlement Core (18:00 IST file), SSI data that is confidential and stays in the region, and email treated as untrusted input. See the [problem statement](../01-discovery/06-problem-statement.md).

## Options considered
A. Knowledge-base copilot · B. Deterministic workflow with LLM steps · C. Agent with approval gate. Scored in the [trade-off matrix](../03-options/03-options-tradeoff-matrix.md): A 3.80 · **B 4.15** · C 3.10.

## Decision
Adopt **Option B** for the pilot: a fixed-path workflow with LLM steps (classify, explain, draft), cited SOP retrieval from a Bedrock Knowledge Base, read-only trade and SSI lookups, and **two human approval gates** (outbound message; batch line). In Sprint 2 it is built as a LangGraph graph with fixed edges and an approval interrupt. In Sprint 3 Step Functions runs the end-of-day batch.

## Consequences
- ✅ The lowest run cost per break (≈ ₹3.6 all-in on real us-east-1 list prices, [cost model v1.1](../02-value/03-token-and-cost-model.md)) and payback in about 4 months ([ROI v1.2](../02-value/02-roi-model-v1.md)).
- ✅ Every step is auditable, and "unapproved writes = 0" holds by design.
- ⚠️ Messy breaks outside the fixed path escalate to a human. Corporate actions are classification + cited SOP only.
- ⚠️ Revisit if the Sprint 2 trial on 10 breaks shows the fixed path failing (see "when we would choose differently" in the matrix). Option C stays available for corporate actions behind the same gate.
- Follow-on ADRs: ADR-002 vector store (2.3), ADR-003 legacy integration pattern (3.4), ADR-004 IaC tool (4.6).
