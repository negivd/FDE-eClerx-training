# Problem statement v1.1 (one page, Day 3 template)

| Field | Value |
|-------|-------|
| Increment | 1.5 |
| Sprint | 1 |
| Owner (role / member) | Client Lead / M1 Vishwadeep Negi |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft v1.1: **awaiting confirmation by the client role-player** (no confirmation recorded in Sprint 1) |
| Last updated | 2026-12-30 |

> Prepared by Vishwadeep Negi (M1). Team members were not available in Sprint 1.


Every value figure in this folder is measured against the problem below. It follows the Day 3 one-page template, uses the [Day 2 interview live notes](02a-interview-live-notes.md) and the success words turned into metrics, and names no technology.

**Markers:** **S** = said by a stakeholder, not yet checked · **M** = measured in the synthetic data pack · **A** = our working assumption, with how we will check it. Synthetic data only; Northbridge Securities is fictional. Status: **Draft v1.1, awaiting client confirmation (Day 3 Lab 2)**. The full criteria sheet, including triage accuracy (SC4) and message quality, is [05-success-criteria.md](05-success-criteria.md). M1–M5/G1 below map to SC3, SC7, SC1, SC2, SC5 and G1.

| | |
|---|---|
| **FOR** | Settlement analysts at Northbridge Securities: **46 analysts and 8 seniors over two shifts** (S, Head of Ops), handling **about 1,200 breaks a day**, rising to **about 1,600** at month end and on index rebalance days (S, Ops dashboard) |
| **WHO NEED** | To clear each trade break correctly **before the settlement cut-off**, and to send counterparties accurate, specific instructions |
| **TODAY** | A break takes **about 22 minutes** (S, ticket timestamps; *to verify*: includes waiting time, because a ticket closes on the counterparty's reply). Walked SSI case: **about 19–20 minutes of touch time over 6 steps** across four systems plus a search of **40+ overlapping, partly contradictory SOPs** (S, Ops lead; conflicts M, data pack README). "Most of the time isn't thinking. It's tabs." **About 35% are escalated** (S, ticket tags), with **about 7 in 10 corporate-action breaks** escalated at **15–20 senior minutes** each (S, Ops lead) |
| **CAUSING** | **About 6% of breaks are still open after T+2** (S, ageing report). With the shorter cycle, "if it isn't fixed by cut-off, it fails": penalties, a day of funding, client complaints and MD escalations (S, Head of Ops; cost per fail unknown → Finance). Handling costs **about ₹264 a break**, or about ₹7.9 crore a year (A: 22 min × ₹12 / min, illustrative; see [ROI model v1](../02-value/02-roi-model-v1.md)). Message problems: about 1–2 a month, mostly a wrong template, and today's mailbox cannot show who changed what (S, Compliance) |
| **WE WILL** | Cut the analyst time and escalations it takes to clear routine breaks, so fewer breaks age past T+2. Each break gets its records gathered, the field in dispute named, the governing SOP section cited and a correction or counterparty message proposed. **An analyst reviews and approves every outbound message and every correction.** Analysts keep control. The aim is capacity for hard breaks, **not a headcount cut** |
| **SCOPE IN** | **Break types:** SSI mismatch and missing or wrong allocation first (48% by brief, 55% by Ops lead; S, to count). The other four types get type identification and the cited SOP only. **Systems (read-only):** trade capture, SSI database, confirmation platform and shared mailbox, Ops wiki. **Actions:** read, classify, look up, cite, draft (allowed if logged, S, Compliance). Approved corrections are prepared as lines for the existing 18:00 IST batch file. **Users:** one pilot team on the desk, using the synthetic data pack |
| **SCOPE OUT** | Sending any message or writing any correction without analyst approval. Any autonomous or direct write to Settlement Core, and any new Core API. Changing SSI reference data (the reference data team owns this through a form). Funding or borrow decisions on insufficient-securities breaks (flag only). Deciding corporate-action entitlements. Real client or counterparty data. Rollout beyond the pilot team. Headcount changes. **"Full automation"** is out of scope: the sponsor's real test is "cleared by cut-off", not who clicks send |
| **ASSUMING** | A1 · True **touch time** is materially below 22 min elapsed → split touch from wait time on 5 tickets per type (AI Builder, Day 3). A2 · SSI + allocation is **48–55%** of volume → count in the 300 historical tickets; the ROI uses 48% until then. A3 · Loaded analyst cost is **₹12 / min** (S, illustrative) → Finance. A4 · Tool-drafted plus analyst-approved satisfies four-eyes **for standard messages** (A: Compliance's "first view", not policy) → four-eyes policy extract. A5 · Trades above a high-value threshold (**about ₹5 crore**, A: "don't guess it") need a second human → policy extract. A6 · Analysts will trust proposals that cite the SOP and need few edits → test in the Sprint 2 demo and the Ops lead's 10-break trial. A7 · The synthetic pack (300 tickets, 120 emails, 5,000 trades, 40 SOPs) is representative enough to build and evaluate on |
| **WITHIN** | C1 · **Four-eyes** on every outbound counterparty message and every instruction to Settlement Core (Compliance). C2 · **No autonomous writes** to Settlement Core. It is batch-only: a flat file at **18:00 IST** with a response by **20:00**, and no API (Core owner). C3 · **No SSI change from an email, ever.** A changed SSI needs a callback to a known number (Compliance and Ops lead; two sources). C4 · Insufficient securities: **flag, don't decide** (Ops lead). C5 · A full audit trail of the input, sources, draft, approver, every edit, the final text and timestamps (Compliance). C6 · Data stays in the **approved AWS region**. **SSI account numbers are confidential** and never appear in logs or traces (InfoSec, Compliance). C7 · Counterparty emails are **untrusted input** and may carry forwarded or injected instructions (InfoSec). C8 · Approved platforms and standard integration patterns only (Enterprise architect). C9 · The pilot budget cap is set by the sponsor **after** the cost model (S, Head of Ops) |
| **MEASURED** | See the table below (from the success words; definitions to be finalised in [05-success-criteria.md](05-success-criteria.md)) |
| **CONFIRMED** | ☐ Head of Settlement Operations (role-player) · ☐ Compliance officer (role-player) · ☐ Ops team lead (role-player) · Date: ____ · Changes requested: ____ |

**MEASURED: success criteria (v1)**

| # | Family | Metric (unit) | Baseline (marker) | Floor → target | How measured | Owner |
|---|--------|---------------|-------------------|----------------|--------------|-------|
| M1 | Outcome | Breaks still open after T+2 (% of daily breaks) | ≈ 6% (S, ageing report) | ≤ 5% → **≤ 4%** (sponsor's stretch: < 3%) | Ageing report, weekly, pilot team vs rest of the desk | Head of Settlement Ops |
| M2 | Outcome | Total cost per break: analyst time plus run cost (₹) | ≈ ₹264 (A: 22 × ₹12) | ≤ ₹250 → **≤ ₹220** | ROI model plus measured run cost per break | Head of Settlement Ops + Finance |
| M3 | Operations | Analyst **touch** minutes per in-scope break, net of review time | ≈ 22 elapsed (S); ≈ 19–20 touch on SSI (S, to measure) | ≤ 18 → **≤ 15** | Ticket touch-time timestamps, assisted vs control; golden set | Ops team lead |
| M4 | Operations | Escalation rate (% of breaks, by break type) | ≈ 35% overall; ≈ 70% corporate actions (S, ticket tags) | ≤ 30% → **≤ 25%** | Ticket escalation tags, weekly | Ops team lead |
| M5 | Quality | Proposals that cite the **correct** SOP section (%) | New | ≥ 85% → **≥ 90%** | 40-case golden set (28 typical, 6 edge, 6 adversarial), segmented by break type | Trust and Eval |
| **G1** | **Hard gate** | **Unapproved outbound messages or writes (count)** | New | **= 0, always.** One breach stops the release | Audit trail on every run, plus red-team tests that show it "failing safely" | Compliance officer |

**Guardrails watched alongside the targets** (must not worsen): unmasked account numbers in logs or traces = 0 · insufficient-securities breaks routed to a human = 100% · actions with a complete audit record = 100% · approved proposals later reversed (rate to be set). **Stop rule:** the M3 floor is missed twice running, or one wrong instruction reaches a counterparty or the Core (S, Head of Ops).

**Weak-to-strong check (Day 3).** No solution or technology is named ✔ · every number has a marker ✔ · scope out is stated, including full automation ✔ · assumptions and constraints are listed separately ✔ · the measures include unapproved writes = 0 ✔

## Confirmation record (Day 3 Lab 2)

| Stakeholder (role-player) | Role | Outcome | Date | Changes requested |
|---------------------------|------|---------|------|-------------------|
| Head of Settlement Operations | Sponsor | ☐ Confirmed ☐ Changed ☐ Rework | pending | |
| Compliance officer | Gatekeeper | ☐ Confirmed ☐ Changed ☐ Rework | pending | |
| Ops team lead | Adoption owner | ☐ Confirmed ☐ Changed ☐ Rework | pending | |

> The confirmation session was not held: team members were not available in Sprint 1. It is carried into Sprint 2 planning.

---

<details>
<summary>v1 (2026-12-28, superseded by v1.1 above; kept for history)</summary>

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

</details>
