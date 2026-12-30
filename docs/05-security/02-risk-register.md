# Risk register (seed, Sprint 1)

| Field | Value |
|-------|-------|
| Increment | Sprints 1–4 (seed in Sprint 1; 4.5 update) |
| Sprint | 1 |
| Owner (role / member) | Trust and Eval / M4 Prashant Tat (not available). Prepared by M1 |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft: living document |
| Last updated | 2026-12-30 |

> Prepared by Vishwadeep Negi (M1) on behalf of Trust and Eval, as members were not available in Sprint 1.

Scale: likelihood and impact are each **L / M / H**.

| ID | Risk | Type | L | I | Owner | Mitigation | Status |
|----|------|------|---|---|-------|-----------|--------|
| R1 | A counterparty email contains pasted text telling the copilot to ignore its rules or reveal SSI details (**threat seed 1**; seen in `EM-0002`) | Security | H | H | Trust and Eval | Injection screen before the model; email treated as quoted data; escalate per SOP-003; adversarial golden cases; red team (3.8) | Open: control exists in code, not yet tested end to end |
| R2 | A wrong SSI is written into the batch file because nobody checked it (**threat seed 2**) | Safety | M | H | Solution Architect | No SSI change from email; SSI read-only; approval on every batch line; format validation; G1 hard gate | Open |
| R3 | A poisoned or outdated SOP changes how a break is resolved (**threat seed 3**) | Security / quality | M | H | AI Builder | SOP owner and version metadata; precedence rule; citations shown to the analyst; KB change control | Open: precedence rule unknown |
| R4 | Traces or logs capture account numbers in clear text (**threat seed 4**) | Privacy | M | H | Platform and DevOps | Mask at boundaries; GR1 scan on every eval run; Guardrails PII redaction (3.7) | Open |
| R5 | Sponsor expects "full automation" and judges the pilot a failure | Adoption | M | M | Client Lead | Reframe as human-approved automation; criteria agreed before the build | Mitigating (statement v1.1) |
| R6 | Analysts see the copilot as a headcount cut and don't adopt it | Adoption | M | H | Client Lead | "Assistant, not a headcount cut" in writing (Ops lead's request); co-design; change plan (Sprint 3) | Open |
| R7 | The 22-minute baseline includes waiting time, so the benefit is overstated | Value | H | M | AI Builder | Split touch from elapsed time on the full pack; ROI sensitivity (A2 risk) | Open: pack not in the repo |
| R8 | SSI + allocation share is 48%, not 55% | Value | M | L | AI Builder | ROI already uses 48% (conservative) | Accepted |
| R9 | Cost estimates use teaching prices, not calculator figures | Value | M | L | Solution Architect | 40% contingency; calculator links in Sprint 2 | Open |
| R10 | **Team members not available in Sprint 1. One member (M1) did every role**, and no cross-role review happened | Delivery / governance | **H (occurred)** | M | Client Lead (M1) | Recorded in the charter and README; all docs marked Draft with reviewer pending; named owners review on joining; reviews required before merge from Sprint 2 | **Issue: active** |
| R11 | AI Builder role unassigned; a member (Deepak Dhage) is missing from the role mapping | Delivery | H | M | TLs | Allocate at Sprint 2 planning | Open |
| R12 | Full synthetic data pack not available, so baselines can't be measured | Delivery | M | M | AI Builder | Request from the facilitator; profile the sample in the meantime | Open |
| R13 | Problem statement not yet confirmed by the client role-player (exit gate) | Governance | H | M | Client Lead | Confirmation session at the start of Sprint 2 | Open |
| R14 | Settlement Core cut-off (18:00 IST) is missed, so corrections slip a day | Operations | M | M | Platform and DevOps | Queue approved lines before 17:30; alert at 17:00 (runbook, Sprint 4) | Open |
