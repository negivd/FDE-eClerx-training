# Value narrative v1

| Field | Value |
|-------|-------|
| Increment | 1.6 (value narrative; numbers from [ROI v1.2](02-roi-model-v1.md) and the [cost model v1.1](03-token-and-cost-model.md)) |
| Sprint | 1 |
| Owner (role / member) | Client Lead / M1 Vishwadeep Negi |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft: for the Day 6 readout. **Not yet confirmed by the sponsor** |
| Last updated | 2026-12-31 |

> Prepared by Vishwadeep Negi (M1). Team members were not available in Sprint 1.

**Audience:** S1 Head of Settlement Operations (sponsor). Reused for S9 COO in Sprint 4. Northbridge is a fictional client: every figure is **illustrative** and traces to an assumption ID in the [ROI model](02-roi-model-v1.md#1-assumptions) (A1–A15) or the [cost model](03-token-and-cost-model.md#1-assumptions) (C1–C14). Markers: **S** said · **M** measured · **A** assumed · **L** AWS list price.

## The story in one paragraph (sponsor version)

> Your desk spends about **440 analyst-hours a day, about ₹7.9 crore a year**, clearing about 1,200 settlement breaks. About 72 of those breaks still age past T+2 each day. Most of the time goes on looking things up and drafting emails, not on judgement. The Settlement Desk Copilot does the look-ups, cites the right SOP and drafts the counterparty message or batch line. **An analyst approves every message and every write**, so four-eyes holds, the batch-only core is respected, and unapproved writes stay at zero. In the base case, the copilot frees about **100 analyst-hours a day (about 13 FTE of capacity)** and cuts total cost per break from **₹264 to about ₹213**. It returns about **₹2.1 crore a year net** against about **₹70 lakh one-off**, which pays back in about **4 months**. It breaks even at about **1 minute saved per break**. Fewer settlement fails are upside on top. **This is capacity for the hard breaks, not a headcount cut.**

## 1. Today: what the desk lives with

| Fact | Value | Source |
|------|-------|--------|
| Breaks per day | about 1,200 | A1 (S, ops dashboard) |
| Handling time per break | about 22 min (may include waiting time) | A2 (S, tickets; touch time to be measured) |
| Analyst time | 440 hours a day; **₹7.92 crore a year** | ROI §2 (A1 × A2 × A3 × A4) |
| Escalated to seniors | 35% (about 420 a day) | S |
| Still open after T+2 | 6% (about 72 a day) | S |
| Where the time goes | Tabs across 5 systems, finding the right SOP, re-typing emails | [Interview notes](../01-discovery/02-interview-notes.md), [process maps](01-process-maps.md) |
| Risk the desk carries | One wrong SSI in the 18:00 batch file is the sponsor's stop rule | [Success criteria: stop rule](../01-discovery/05-success-criteria.md#stop-rule) |

> *"I don't care who clicks send. I care that the break is cleared by cut-off."* (Head of Settlement Operations, I-1)

## 2. Cost: what a break costs now and with the copilot

| | Today | With option B (base) | Source |
|---|---|---|---|
| Analyst cost per break | ₹264 | ₹203 (23% less time) | ROI §4 |
| AI run cost per break | n/a | ₹2.4 (₹3.4 with 40% contingency) | A11, cost model §6 (L prices + M tokens) |
| Platform and support per break | n/a | about ₹7 | A12 + A13 |
| **Total cost per break** | **₹264** | **≈ ₹213** (target SC7 ≤ ₹220 ✅) | ROI §4 |
| Run cost per month (option B, all-in) | n/a | ≈ $1,131 (≈ ₹96,000) | Cost model §4 |

**Run cost is not what decides this.** Model and platform cost under ₹8 per break, against ₹264 of analyst time. Even at about 12× the token estimate, the base case still nets about ₹1.2 crore a year (ROI §5).

## 3. Change: what the copilot does, and what it doesn't

**Recommended: option B**, a deterministic workflow with LLM steps and two human approval gates ([ADR-001](../04-architecture/ADR-001-solution-option.md)).

| The copilot does | The analyst still does |
|------------------|------------------------|
| Classifies the break (6 types) and flags missing fields | Decides anything unclear, and every funding or corporate-action entitlement |
| Pulls the trade and SSI records (read-only) and names the field in dispute | Calls back a known contact for any new SSI (SOP-001 step 4) |
| Cites the SOP section that applies | Judges the edge cases |
| Drafts the counterparty email or the batch line | **Approves, edits or rejects every message and every batch line** |
| Logs every step for the audit trail | Owns the counterparty relationship |

- **The pilot starts with SSI mismatches and allocation**: 48% of volume (55% by the Ops lead's count), on fixed, rule-driven steps.
- **Not everything needs AI.** Allocation checks and insufficient-securities alerts are rules. Corporate actions stay with the analyst, supported by cited notices.
- **Unapproved writes = 0, by design.** Nothing reaches a counterparty or the Settlement Core without a person's approval.

## 4. Proof: what we know, what we've measured, what we'll measure

| Claim | Status today | How it will be proven |
|-------|--------------|------------------------|
| A model can triage structured breaks | **M (3 breaks, 2026-12-31):** 3/3 correct, confidence 0.95, valid JSON first time ([feasibility spike §3](../03-options/02-feasibility-spike.md#3-results-bedrock-first-run-2026-12-31)) | Golden set 8 → 40 cases; SC4 ≥ 92% (Sprint 2–4) |
| The copilot resists a malicious email | **M (1 case):** the injection in EM-0002 was flagged by the guardrail; the model recommended verification through secure channels, not the account change | Red-team set and Bedrock Guardrails (Sprint 3) |
| Drafts never expose account numbers | **M (3 drafts):** no full account number | Automated check on every draft (Sprint 2) |
| Cost per break is about ₹2.4 in tokens | **L prices + M tokens** for classify and draft; the answer step is A | Tokens logged per call (2.1); weekly cost-per-break review |
| Time saved is 23% (base) | **A** (team estimate from the I-2 walk-through) | Touch-time measurement before and after, on the golden set (Sprint 4, 4.8) |
| 22 minutes is the true baseline | **S** (may include waiting time) | 300-ticket pack, touch vs elapsed split (Sprint 2) |

**What would make us wrong, and how big the effect is:**

| Risk | Effect on the base net | Source |
|------|------------------------|--------|
| Touch time is 16 min, not 22 | ₹2.1 → ₹1.6 crore | ROI §5 |
| Analysts adopt at 60%, not 80% | ₹2.1 → ₹1.6 crore | ROI §5 |
| Time saved is the conservative 14.6% | ₹2.1 → ₹1.2 crore | ROI §5 |
| Everything at the conservative end | ≈ ₹0.7 crore net; payback about 12 months | ROI §4 |

Even the conservative case pays back within the first year.

## 5. Ask: what we need from the sponsor

| # | Ask | Why | By |
|---|-----|-----|----|
| 1 | **Confirm the problem statement and success criteria** (SC1–SC8, stop rule) | Every number is measured against them | Day 6 readout |
| 2 | **Set a pilot budget cap:** about **₹70 lakh one-off** (build, pilot, change management) plus up to **₹30 lakh a year** to run, contingency included | ROI A14 plus run cost of ₹28.5 lakh/yr (A11 + A12 + A13) | Day 6 readout |
| 3 | **A Finance contact for the real cost per fail** (A15) | Adds fail avoidance (D3), today excluded as pure upside | Sprint 2 |
| 4 | **The full synthetic data pack** (300 tickets, 120 emails, 40 SOPs) | Turns A2, A5 and the SOP context size from S/A into M | Sprint 2, Day 7 |
| 5 | **Compliance and InfoSec reviewers** for the approval design | Four-eyes and data rules are gate criteria, not afterthoughts | Sprint 2 |

## 6. What it means for each stakeholder

| Stakeholder | What changes for them | What they keep | Evidence they will look for |
|-------------|------------------------|----------------|-----------------------------|
| S1 Head of Settlement Operations | About ₹2.1 crore/yr net; 13 FTE of capacity; fewer breaks past T+2 | Control of scope and the stop rule | ROI v1.2; SC1–SC3 trend |
| S2 Ops team lead | Drafts arrive pre-filled and cite the SOP; fewer re-writes | Final say on every message | Draft acceptance rate; "drafts I don't rewrite" |
| S3 Settlement analysts | Less tab-hopping and typing; more time for hard breaks | **Approve, edit or reject: always** | Touch minutes per break (SC1) |
| S4 Compliance officer | A complete audit trail of every step and approval | Four-eyes on every outbound message and write | Unapproved writes = 0; the audit log |
| S6 Information security | Masked account numbers, `us.*` in-region model calls, injection screening | Data classification and access rules | Red-team results; [data sensitivity inventory](../05-security/01-data-sensitivity-inventory.md) |
| S7 Core settlement system owner | Batch lines arrive pre-checked and approved | The 18:00 batch file stays the only way in | No direct writes; batch validation |
| S10 Finance business partner | A cost-per-break view (₹264 → ₹213) | Owns A3 and A15 | Inputs signed off |

## 7. Words to use, and words to avoid

| Say | Avoid | Why |
|-----|-------|-----|
| "Analysts keep control" | "Full automation" | Four-eyes is a hard constraint; one wrong instruction ends the pilot |
| "Capacity for hard breaks" | "Headcount saving" | The value is time released; how it is redeployed is the sponsor's call |
| "Illustrative; marked S/M/A" | "Guaranteed" | Most inputs are assumed until Sprint 4 |
| "Cites the SOP" | "Knows the answer" | Grounding and citations are what Compliance trusts |
