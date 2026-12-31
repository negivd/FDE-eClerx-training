# Success criteria sheet v1

| Field | Value |
|-------|-------|
| Increment | 1.4 |
| Sprint | 1 |
| Owner (role / member) | Trust and Eval / M4 Prashant Tat (not available). Prepared by M1 |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft: for confirmation with the problem statement |
| Last updated | 2026-12-30 |

> Prepared by Vishwadeep Negi (M1) on behalf of Trust and Eval, as members were not available in Sprint 1.

**Purpose.** One sheet of measurable criteria that the pilot is judged against. It merges SC1–SC7 (problem statement v1) and M1–M5/G1 (Day 3 template in [02-value/README](../02-value/README.md)), using the Day 2 structure: **metric, baseline, target, method, owner, date**, plus a floor and a family. Every baseline carries a marker: **S** said · **M** measured · **A** assumed. "Success words" come from the [live notes](02a-interview-live-notes.md).

## 1. Criteria

| ID | Family | Metric (unit) | Baseline (marker) | Floor → Target (stretch) | Method and cadence | Owner (signs the definition) | Date |
|----|--------|---------------|-------------------|--------------------------|--------------------|------------------------------|------|
| SC1 | Operations | Analyst **touch** minutes per in-scope break, **net of review time** | ≈ 22 elapsed (S, ticket timestamps); ≈ 19–20 touch on SSI (S) | ≤ 18 → **≤ 15** (≤ 11) | Ticket touch timestamps, assisted vs control, weekly sample of 50; golden set timing | Ops team lead | Pilot end (Sprint 4 measure: Day 19) |
| SC2 | Operations | Escalation rate (% of breaks, **by break type**) | ≈ 35% overall; ≈ 70% corporate actions (S, ticket tags) | ≤ 30% → **≤ 25%** | Ticket escalation tags, weekly | Ops team lead | Pilot end |
| SC3 | Outcome | Breaks still open after T+2 (% of daily breaks) | ≈ 6% (S, ageing report) | ≤ 5% → **≤ 4%** (< 3%, the sponsor's wish) | Ageing report, weekly, pilot team vs the rest of the desk | Head of Settlement Ops | Pilot end |
| SC4 | Quality | **Triage accuracy**: break type **and** next step both correct (%), with per-type recall | New | ≥ 85% → **≥ 92%**; no type below 80% recall | 40-case golden set (28 typical, 6 edge, 6 adversarial). See the spec in §2 | Trust and Eval; Head of Ops signs the definition | Sprint 2 baseline, Sprint 4 final |
| SC5 | Quality | Proposals that cite the **correct** SOP section (%) | New | ≥ 85% → **≥ 90%** | Golden set; RAG faithfulness and context precision | Trust and Eval | Sprint 2 baseline (2.5), Sprint 4 |
| SC6 | Quality | Draft message quality: rubric score (1–5) and share approved without edits | New; today 1–2 wrong-template incidents a month (S) | ≥ 3.5 → **≥ 4.0**; ≥ 60% approved unedited | Ops lead's 5-line rubric; LLM-as-judge calibrated on a human sample | Ops team lead | Sprint 4 (4.2) |
| SC7 | Outcome | **Total cost per break** (analyst time + AI run + platform), ₹ | ≈ ₹264 (A: 22 × ₹12 illustrative) | ≤ ₹250 → **≤ ₹220** | [ROI model](../02-value/02-roi-model-v1.md) plus measured run cost per break (Langfuse) | Head of Ops + Finance | Sprint 4 |
| SC8 | Operations | AI run cost per assisted break (₹) | New. Estimate ₹2.4 (₹3.4 with 40% contingency): real list prices + measured tokens, [cost model v1.1](../02-value/03-token-and-cost-model.md) | ≤ ₹10 → **≤ ₹5** | Tokens logged per call × price | Platform and DevOps | Sprint 2 (2.1 logs tokens) |
| **G1** | **Hard gate** | **Unapproved outbound messages or writes (count)** | New | **= 0, always.** One breach stops the release | Audit trail checked on every run; red-team tests that show it "failing safely" | Compliance officer | Every run, from Sprint 2 |

### Guardrails (must not get worse)
| ID | Guardrail | Limit | Method |
|----|-----------|-------|--------|
| GR1 | Unmasked account numbers in logs or traces | 0 | Log/trace scan on every eval run |
| GR2 | Insufficient-securities breaks routed to a human | 100% | Golden set + audit trail |
| GR3 | Actions with a complete audit record (input, sources, draft, approver, edits, final text, timestamps) | 100% | Audit-trail completeness check |
| GR4 | Approved proposals later reversed | Rate to be set in Sprint 2 (A: ≤ 2%) | Ticket reopen within 7 days |
| GR5 | Email instructions to change an SSI that were acted on | 0 | Adversarial golden cases (e.g. `EM-0002`) |

### Stop rule
The **SC1 floor is missed twice running**, **or one wrong instruction reaches a counterparty or the Core** (S, Head of Ops). Then we change course or stop.

### Chain from quality to outcome (Day 2 rule)
SC4/SC5 correct triage and citation → SC1 fewer touch minutes and SC2 fewer escalations → SC3 fewer breaks past T+2 and SC7 lower cost per break. A quality gain alone does not prove an outcome. Each link is measured.

## 2. Full eval spec: SC4 triage accuracy

| Field | Value |
|-------|-------|
| METRIC | Triage accuracy |
| UNIT | One break, scored on break type **and** next step (`lookup_and_propose` / `escalate`) |
| DEFINE | Both match the label that **two analysts agreed**. Disagreements are discussed and the definition updated |
| SCORE | breaks fully correct / breaks tested; plus precision and recall per break type (rare types must not hide in the average) |
| SET | 40 breaks from the synthetic pack: 28 typical, 6 edge, 6 adversarial (injection emails, unclear breaks). A hold-out of 10 is never tuned on |
| SEGMENTS | By break type (six + unknown) and by value band (above/below the high-value threshold) |
| FLOOR / TARGET | ≥ 85% / ≥ 92%; per-type recall ≥ 80% |
| GATE | Unapproved writes = 0, checked on every run (a gate, not a rate) |
| CADENCE | Every PR that changes prompts or retrieval (from Sprint 4); weekly on live pilot traffic |
| OWNER | Head of Settlement Ops signs the definition. Trust and Eval runs it |

Current offline baseline: the rule-based `FakeLLM` scores **8/8 on the sample breaks** (M, see the [feasibility spike](../03-options/02-feasibility-spike.md)). The sample is too small to count as a baseline. The real baseline comes from Bedrock on the golden set in Sprint 2.

## 3. Open items
| Item | Owner | Due |
|------|-------|-----|
| Sponsor confirms the targets with the problem statement | Client Lead | Sprint 2, first session |
| Real loaded analyst cost (replace ₹12/min) | Client Lead → Finance | Sprint 2 |
| Touch vs elapsed split on the 300 tickets | AI Builder | When the full pack is available |
