# Process maps: as-is, to-be and gap

| Field | Value |
|-------|-------|
| Increment | 1.6 (process maps; ROI is in [02-roi-model-v1.md](02-roi-model-v1.md)) |
| Sprint | 1 |
| Owner (role / member) | Client Lead / M1 Vishwadeep Negi, with Solution Architect input (M2, not available) |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft |
| Last updated | 2026-12-30 |

> Prepared by Vishwadeep Negi (M1). Team members were not available in Sprint 1.


The process maps show **as-is** (how a break is worked today, in the analysts' own words), **to-be** (how it works with the change, with a person still in the right places) and **the gap** (the value story, the build list and the input to the [ROI model v1](02-roi-model-v1.md)). The maps follow the Day 3 structure: five steps in three swimlanes, with time, waits and handoffs marked, and a source for every mark. Markers are the same as above (**S** said · **M** measured · **A** assumed).

### As-is: handling a break today

Swimlanes: **Settlement analyst** · **Systems and knowledge** (trade capture, SSI database, confirmation platform, shared mailbox, Ops wiki) · **Counterparty and senior**. Times come from the Ops lead's walked SSI case (similar to `BRK-0001`).

```mermaid
flowchart LR
    subgraph AN["Settlement analyst"]
        A1["1 · Break flagged<br/>open ticket + trade<br/>⏱ 2 min (S)"]
        A2["2 · Read the SOP<br/>pick between conflicting SOPs<br/>⏱ 5 min (S)"]
        A3["3 · Check records<br/>SSI lookup + compare email/PDF<br/>⏱ 6–7 min (S)"]
        A4["4 · Email counterparty<br/>edit old template + log ticket<br/>⏱ 6 min (S)"]
        A5{"5 · Resolve or escalate?"}
        A6["Correction keyed for<br/>18:00 IST batch file"]
    end
    subgraph SY["Systems and knowledge"]
        S1[("Trade capture")]
        S2[("Ops wiki<br/>40+ SOPs, some contradict")]
        S3[("SSI DB · confirmation<br/>platform · shared mailbox")]
        S4[("~12 templates,<br/>untouched for 2 years")]
        S5[("Settlement Core<br/>batch only, response by 20:00")]
    end
    subgraph CP["Counterparty and senior"]
        C1["Counterparty reply<br/>⌛ 20 min to next morning (S)"]
        C2["Senior handles escalation<br/>≈35% of breaks · 15–20 min (S)<br/>corporate actions ≈70% (S)"]
    end
    A1 <--> S1
    A1 --> A2
    A2 <--> S2
    A2 --> A3
    A3 <--> S3
    A3 --> A4
    A4 <--> S4
    A4 -- "handoff + wait" --> C1
    C1 --> A5
    A5 -- "fixed" --> A6
    A5 -- "escalate" --> C2
    C2 --> A6
    A6 -- "four-eyes: maker + checker" --> S5
```

| # | Step | What to mark | Pain | Source |
|---|------|--------------|------|--------|
| 1 | Break flagged | About 1,200 a day, about 1,600 at peaks. Open the ticket, then the trade in trade capture: **2 min** | Volume spikes at month end | S, Ops dashboard (Head of Ops); S, walked case |
| 2 | Read the SOP | 40+ SOPs that overlap and contradict ("two came up and they disagree"). Seniors know which one wins: **5 min** | Tribal knowledge, no precedence rule | S, Ops lead; M, data pack README |
| 3 | Check records | SSI database lookup (**2–3 min**), then compare with the counterparty email and confirmation PDF (**4 min**) | "It's tabs": switching between four systems | S, Ops lead; system inventory (1.3) |
| 4 | Email the counterparty | Edit a template from the shared mailbox (**4 min**) and log the ticket (**2 min**). Then **wait 20 min to the next morning**. Unmatched confirmations are chased up to 3× a day ("12 min of our time, 6 hours of waiting") | Wrong-template errors happen 1–2 times a month, and the mailbox doesn't show who changed what | S, Ops lead; S, Compliance |
| 5 | Resolve or escalate | **About 35%** escalate, at **15–20 senior min** each; corporate actions escalate about 70% of the time. Corrections go into the 18:00 IST batch, so a fix after 18:00 misses the cycle | Shorter cycle: "if it isn't fixed by cut-off, it fails". About 6% still open after T+2 | S, ticket tags; S, Core owner; S, ageing report |
| | **Total** | **Touch time ≈ 19–20 min** on a simple SSI break, against **≈ 22 min elapsed** in tickets (elapsed includes the wait) | | S; *to measure* on 5 tickets per type (AI Builder) |

### To-be: option B (deterministic workflow) for SSI and allocation

The Day 3 deck says the to-be map depends on the option: **A** knowledge-base assistant, **B** deterministic workflow, **C** agent with approval gate. We lean towards **B** for the pilot slice. SSI and allocation breaks follow fixed, rule-driven steps (a reference check, then an email), so a fixed workflow that classifies, retrieves and drafts fits them better than an agent choosing its own tools ([interview notes](../01-discovery/02-interview-notes.md) I-2). The other four types get classification and the cited SOP only. **Day 5 (1.8) compares A, B and C formally.**

```mermaid
flowchart LR
    subgraph AN["Settlement analyst"]
        B4{"4 · Review, edit, approve<br/>⏱ 6–8 min (A)<br/>🔒 GATE 1: message"}
        B5{"5 · Approve batch line<br/>🔒 GATE 2: write<br/>+ second human if high value (A)"}
        X1["Exceptions worked by a person<br/>low confidence · corporate action ·<br/>insufficient securities → funding desk"]
    end
    subgraph SY["Workflow and systems (read-only, every step logged)"]
        B1["1 · Break flagged and classified<br/>6 types + confidence"]
        B2["2 · Cite the governing SOP section<br/>applies the precedence rule"]
        B3["3 · Gather trade, SSI and confirmation<br/>name the field in dispute<br/>draft email + proposed correction"]
        G["Guardrails: email = untrusted input ·<br/>no SSI change from email → callback ·<br/>account numbers masked in logs"]
        AU[("Audit trail: input, sources, draft,<br/>approver, edits, final text, timestamps")]
        S5[("Settlement Core<br/>18:00 IST batch file")]
    end
    subgraph CP["Counterparty and senior"]
        C1["Counterparty reply ⌛<br/>chasers drafted for approval"]
        C2["Senior: fewer, harder escalations<br/>with sources already gathered"]
    end
    B1 --> B2 --> B3 --> B4
    B1 -. "low confidence or<br/>out-of-scope type" .-> X1
    B3 -.- G
    B4 -- "approved: sent" --> C1
    B4 -. "rejected or edited" .-> AU
    C1 --> B5
    B5 -- "approved lines only,<br/>before 18:00 cut-off" --> S5
    X1 --> C2
    B4 --> AU
    B5 --> AU
```

**Where a person stays in the loop:** approval of **every outbound message** (Gate 1) and **every write or batch line** (Gate 2). Gate 2 adds a second human above the high-value threshold (about ₹5 crore, A, to be confirmed from the policy extract). People also make every exception decision: funding or borrow, corporate-action entitlements, SSI changes (callback plus a reference-data form) and low-confidence breaks. Reads, classification, lookups and drafts run without approval but are logged (S, Compliance). **Hard gate: unapproved messages or writes = 0.**

### The gap: what changes, what it is worth, what must be built

| Step | As-is analyst min (S) | To-be analyst min (A) | What changes | Stays human | Must be built | ROI driver |
|------|----------------------|----------------------|--------------|-------------|---------------|------------|
| 1 Break flagged | 2 | ≈ 0.5 | Ticket and trade opened and classified automatically | Override of the break type | Classifier, ticket and trade-capture read connectors | D1 |
| 2 Read the SOP | 5 | ≈ 0.5 | The governing SOP section is cited, with conflicts resolved by rule | Judgement when the cited SOP looks wrong | SOP knowledge base, **SOP precedence rule** (Ops lead, Day 3) | D1, D2 |
| 3 Check records | 6–7 | ≈ 1 | SSI, trade and confirmation are compared and the field in dispute is named | Checking the highlighted difference | SSI and confirmation read connectors, email parsing with injection guardrails, masking | D1 |
| 4 Email the counterparty | 6 | 6–8 (review) | Draft in the Ops lead's 5-line format; chasers drafted too | **Approve, edit or reject every message** | Drafting, approval UI, audit trail, message-quality rubric | D1 |
| 5 Resolve or escalate | senior 15–20 on ≈35% | fewer escalations, with sources pre-gathered | Approved corrections queued before 18:00 | **Approve every batch line**; all exceptions | Batch-file builder and validator, high-value second approver, escalation pack | D2, D3 |
| **Total (SSI break)** | **≈ 19–20 touch** | **≈ 8–10 incl. review** (A) | **≈ 40–55% touch time saved per assisted SSI break.** ROI base uses 40% for SSI and 35% for allocation, net of review | | | |

**How the gap feeds the ROI model:**
- **D1, handling time:** steps 1–4. The to-be minutes are estimates (A6 in the ROI model) and get re-measured on the golden set in Sprint 4.
- **D2, escalations:** steps 2 and 5, because cited SOPs and pre-gathered sources should mean fewer escalations (A8).
- **D3, fail avoidance:** queuing approved fixes before the 18:00 cut-off should mean fewer breaks open after T+2. This is excluded from the ROI until the cost per fail is known (A15).

**Not changed by the to-be:** the counterparty's wait, Core's batch-only window, the reference data team owning SSI changes, and the funding desk owning insufficient-securities decisions.

**Open items for the maps:** time 5 tickets per break type to replace the S timings with M (AI Builder, Day 3) · draw the allocation-break variant · get the SOP precedence rule and the high-value threshold · redraw the to-be if Day 5 picks option A or C.

