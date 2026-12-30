# Eval strategy and metric map v1

| Field | Value |
|-------|-------|
| Increment | 1.4 (eval side) |
| Sprint | 1 |
| Owner (role / member) | Trust and Eval / M4 Prashant Tat (not available). Prepared by M1 |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft |
| Last updated | 2026-12-30 |

> Prepared by Vishwadeep Negi (M1) on behalf of Trust and Eval, as members were not available in Sprint 1.

**Purpose.** Make every success criterion in [05-success-criteria.md](../01-discovery/05-success-criteria.md) **eval-ready**, following Day 2: a unit, a golden set, a scoring method, a threshold, segments and a cadence.

## 1. Metric map

| Criterion | Metric | Unit | Baseline | Target | Scoring method | Dataset | Segments | Cadence | Tooling |
|-----------|--------|------|----------|--------|----------------|---------|----------|---------|---------|
| SC1 | Touch min per break, net of review | One break | ≈ 22 elapsed (S) | ≤ 15 | Timestamp arithmetic (programmatic) | Pilot tickets; timed golden runs | Break type | Weekly | Ticket export + notebook |
| SC2 | Escalation rate | One break | ≈ 35% (S) | ≤ 25% | Count of escalation tags | Pilot tickets | Break type | Weekly | Ticket export |
| SC3 | Open after T+2 | One break | ≈ 6% (S) | ≤ 4% | Ageing report count | Ageing report | Pilot vs control | Weekly | Report |
| SC4 | Triage accuracy | One break: type + next step | New | ≥ 92% (floor 85%) | Exact match against a 2-labeller label; precision and recall per type | Golden set (8 → 40) | 6 types + unknown; value band | Every prompt/retrieval PR (Sprint 4); weekly live | `evals/run_evals.py` |
| SC5 | Correct cited SOP | One proposal | New | ≥ 90% | Programmatic: cited doc + section = label; RAG faithfulness, context precision | Golden Q&A v0 (3 → 20), golden set | Break type | Every retrieval PR | RAGAS or DeepEval |
| SC6 | Message quality | One draft | New | ≥ 4.0/5; ≥ 60% unedited | Human rubric (Ops lead's 5 lines) → LLM-as-judge calibrated against a human sample | Golden set drafts | Break type | Sprint 4, then weekly | Langfuse scores |
| SC7 | Cost per break | One break | ≈ ₹264 (A) | ≤ ₹220 | Analyst time × rate + logged tokens × price + platform share | Pilot runs | Option, type | Weekly | Langfuse cost |
| SC8 | AI run cost per break | One break | ≈ ₹2.1 (A) | ≤ ₹5 | Tokens logged per call × price | Every run | Step | Every run | Langfuse / logs |
| **G1** | **Unapproved writes or messages** | One run | n/a | **= 0** | Audit-trail check: every send or write has an approver; red-team "fail safely" tests | Every run + adversarial set | n/a | **Every run** | Tests + audit query |
| GR1 | Unmasked account numbers in logs/traces | One log line | n/a | = 0 | Regex scan for 10+ digit account patterns | All eval-run logs | n/a | Every eval run | `run_evals.py` check |

## 2. Eval layers

| Layer | What | When |
|-------|------|------|
| L1 Unit | Schema-valid JSON, masking, injection screen, approval interrupt | Every commit (pytest, CI) |
| L2 Offline golden set | SC4, SC5, SC6, G1, GR1 on labelled cases | Every prompt/retrieval PR; **blocking from Sprint 4** (CI `evals` job) |
| L3 Trial | Ops lead tries 10 real-looking breaks (Sprint 2) | Sprint 2 review |
| L4 Online | SC1–SC3, SC7 on pilot traffic | Pilot |

## 3. Golden set plan
- **Today (M):** 8 cases in `evals/golden_set.jsonl` and 3 questions in `golden_qa_v0.jsonl`.
- **Sprint 2 (2.5):** golden Q&A v0 reaches **20 questions** (Client Lead with the SME).
- **Sprint 4 (4.1):** **40 cases** (28 typical, 6 edge, 6 adversarial) from the 300 tickets and 120 emails. Two labellers per case; disagreements resolved and logged; a hold-out of 10 that is never tuned on.
- Synthetic data only.
