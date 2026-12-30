# Problem statement v1

| Field | Value |
|-------|-------|
| Increment | 1.5 |
| Sprint | 1 |
| Owner (role / member) | Client Lead / M1 |
| Reviewer (different role) | Trust and Eval / M5 |
| Status | Draft: for confirmation by the client role-player |
| Last updated | 2026-12-28 |

## Problem
Northbridge Securities' settlement operations desk handles **about 1,200 trade breaks a day** at **about 22 minutes each**. Around **35% are escalated** and **about 6% are still open after T+2**. Most handling time goes on looking up records across systems, finding the right SOP among 40+ that overlap, and drafting counterparty emails ([interview synthesis](02-interview-notes.md#8-synthesis)). The move to a shorter settlement cycle has shrunk the time available to fix a break, so slow handling now turns into **settlement fails**: penalties, funding cost, client complaints and regulatory reporting.

**We will help settlement analysts clear trade breaks faster and with fewer escalations and fails, without adding operational or compliance risk. Every outbound message and every write stays human-approved.**

## Scope
| In scope (pilot) | Out of scope |
|------------------|--------------|
| Classify incoming breaks into the six break types, with a confidence score | Sending any counterparty message without analyst approval |
| Look up trade and SSI records (read-only) and point out the field in dispute | Any direct or autonomous write to Settlement Core; building a Core API |
| Retrieve and **cite** the relevant SOP section | Funding or borrow decisions on insufficient-securities breaks (flag only) |
| Draft resolution guidance and counterparty emails for **SSI mismatch and missing or wrong allocation first** (48–55% of volume) | Changing SSI reference data |
| Prepare approved corrections as lines in the 18:00 IST batch file | Real client or counterparty data (synthetic data pack only) |
| Classification plus SOP retrieval for the other four break types | Replacing analysts, or changing headcount |
| Audit trail of every step, source and approval | Production rollout beyond the pilot desk |

## Assumptions
- A1. The client's baseline figures are approximately right. The 22-minute figure is still to be split into touch time and elapsed time.
- A2. Loaded analyst cost is about INR 12 per minute (illustrative, from the sponsor).
- A3. The synthetic data pack (300 tickets, 120 emails, 5,000 trades, 40 SOPs) is representative enough to build and evaluate the pilot.
- A4. Analysts will use the copilot if it saves time and they keep control (Ops lead).
- A5. Escalations fall when SOP guidance is cited and the field in dispute is pointed out.

## Constraints
- C1. **Four-eyes** on every outbound counterparty message. **No autonomous writes** to Settlement Core (Compliance).
- C2. Settlement Core is **batch only**: a flat file at **18:00 IST**, with a response by **20:00**. No API (core owner).
- C3. Data stays in the **approved AWS region**. **SSI data is confidential**: account numbers never appear in logs or traces (InfoSec).
- C4. Approved AWS platforms and standard integration patterns only (Enterprise architect).
- C5. Counterparty emails are untrusted input that may carry injected instructions.
- C6. The sponsor sets the pilot budget cap after seeing the cost model ([ROI model v1](../02-value/02-roi-model-v1.md)).

## Success criteria (v1, targets to be finalised with Trust and Eval in [05-success-criteria.md](05-success-criteria.md))
| # | Metric | Baseline | Pilot target | How measured |
|---|--------|----------|--------------|--------------|
| SC1 | Mean analyst handling time per break | ≈ 22 min | **≤ 15 min** (−30%) on in-scope breaks | Ticket touch-time timestamps, copilot-assisted vs control |
| SC2 | Breaks escalated to a senior or compliance | ≈ 35% | **≤ 25%** | Ticket escalation tags |
| SC3 | Breaks still open after T+2 | ≈ 6% | **≤ 4%** | Ageing report |
| SC4 | Break-type classification accuracy | n/a | **≥ 90%** | Golden set (Sprint 4) |
| SC5 | Answers that cite the correct SOP section | n/a | **≥ 90%** | Golden set, RAG faithfulness and context precision |
| SC6 | Total cost per break (analyst time plus AI run plus platform) | ≈ INR 264 | **≤ INR 220** | ROI model plus Langfuse cost per run |
| SC7 | **Unapproved outbound messages or writes** (safety) | n/a | **= 0** | Audit trail plus red-team results |

## Sign-off
| Stakeholder | Role | Decision | Date |
|-------------|------|----------|------|
| Head of Settlement Operations (role-player) | Sponsor | ☐ Confirmed ☐ Changes requested | |
| Compliance officer (role-player) | Gatekeeper | ☐ Confirmed ☐ Changes requested | |
| Ops team lead (role-player) | Adoption owner | ☐ Confirmed ☐ Changes requested | |
