# Sprint 1 review: gate check

| Field | Value |
|-------|-------|
| Sprint | 1 · Review day: Day 6 |
| Prepared by | M1 Vishwadeep Negi |
| Date | 2026-12-30 |
| Proposed outcome | **Accepted with rework** (for the mentor to confirm) |

> **Availability:** team members were not available in Sprint 1. M1 prepared every deliverable. There was **no cross-role review** and **no client role-player confirmation**. Those two items are the rework.

## 1. Exit gate (brief p.6)

| # | Gate criterion | Evidence | Status |
|---|----------------|----------|--------|
| G-1 | Stakeholder map and a problem statement with measurable success criteria are **accepted by the client role-player** | [Stakeholder map v1.1](../../docs/01-discovery/01-stakeholder-map.md) · [Problem statement v1.1](../../docs/01-discovery/06-problem-statement.md) · [Success criteria](../../docs/01-discovery/05-success-criteria.md) | ⚠️ Content complete; **confirmation pending** |
| G-2 | Options matrix with cost and value rationale is complete, and a preferred option is recommended | [Trade-off matrix](../../docs/03-options/03-options-tradeoff-matrix.md) (B preferred, 4.15) · [Cost model](../../docs/02-value/03-token-and-cost-model.md) · [ROI v1.2](../../docs/02-value/02-roi-model-v1.md) · [Try-it log](../../docs/03-options/04-day4-try-it-log.md) · [ADR-001](../../docs/04-architecture/ADR-001-solution-option.md) | ✅ Complete: real list prices and measured tokens (calculator share links pending) |
| G-3 | Every member has a role log for their Sprint 1 role | [M1](role-logs/M1-client-lead.md) · [M2](role-logs/M2-solution-architect.md) · [M3](role-logs/M3-platform-devops.md) · [M4](role-logs/M4-trust-eval.md) | ⚠️ M1 complete; M2–M4 are stubs saying "member not available". M5–M9 had no Sprint 1 role |

## 2. Increments

| ID | Increment | Acceptance criteria met? | Gap / rework |
|----|-----------|--------------------------|--------------|
| 1.0 | Repo and sandbox | Repo ✅ · README with roles ✅ · no secrets ✅ · first Converse call ⏳ | M1 to run the call ([steps](../../docs/07-runbook/01-environments-and-sandbox.md#2-first-converse-call-click-level)) |
| 1.1 | Stakeholder map | ✅ 14 stakeholders; champion S1, sceptic S6, gatekeeper S4; grid; interview plan | Place S10–S14 on the grid |
| 1.2 | Pain-point log | ✅ 14 pain points tagged; 5 rejected as agent candidates; six-type screen | n/a |
| 1.3 | Interviews + inventory | ✅ 3 role-played interviews (+3 more); 8-system inventory | Two system owners unknown |
| 1.4 | Success criteria | ✅ 8 metrics + G1 gate; accuracy, time, cost, safety; one full eval spec | Sponsor sign-off |
| 1.5 | Problem statement | ✅ content · ❌ client confirmation | Confirmation session |
| 1.6 | Process map + ROI | ✅ as-is, to-be, gap; ROI v1.2 with sensitivity line and swing ranking; [value narrative](../../docs/02-value/04-value-narrative.md) | Touch-time measurement (full pack) |
| 1.7 | Token and cost model | ✅ tokens by step; A and B costed (+C rough); sensitivity · ⚠️ teaching prices | Pricing Calculator links |
| 1.8 | Options matrix | ✅ three options scored; B preferred; "when we would choose differently" | Cross-role review |
| 1.9 | Sprint review | ✅ this file + [readout](readout.md) | 10-minute readout to be delivered; individual design assessment (Day 6) |

## 3. Rework list for the start of Sprint 2
1. Client role-player confirms the problem statement and success criteria (G-1).
2. Named owners (M2 Tejas, M3 Kalpana, M4 Prashant) review and take over their documents. Each review goes through a PR approved by someone in a different role.
3. M1 runs the first Converse call; budget alarm set up.
4. Allocate AI Builder and the members still to be allocated (M5–M9, including Deepak Dhage, who is not in the mapping). Agree the Sprint 2 rotation grid.
5. Get the full synthetic data pack. Run the baseline check.
