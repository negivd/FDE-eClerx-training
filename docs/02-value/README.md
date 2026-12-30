# 02 · Value

The value case: what the copilot is worth, what it costs per break, and how the numbers hold up against the baseline.

**Sprint 1 (Days 3–4), revisited in Sprints 3 and 4** · **Owner:** Client Lead (value), Solution Architect (cost) · **Reviewer:** a different role

## Problem statement (Increment 1.5 · Day 3 template)

Every value figure in this folder is measured against the problem below. It follows the Day 3 one-page template, uses the [Day 2 interview live notes](../01-discovery/02a-interview-live-notes.md) and the success words turned into metrics, and names no technology.

**Markers:** **S** = said by a stakeholder, not yet checked · **M** = measured in the synthetic data pack · **A** = our working assumption, with how we will check it. Synthetic data only; Northbridge Securities is fictional. Status: **Draft v1, for client confirmation (Day 3 Lab 2)**.

| | |
|---|---|
| **FOR** | Settlement analysts at Northbridge Securities: **46 analysts and 8 seniors over two shifts** (S, Head of Ops), handling **about 1,200 breaks a day**, rising to **about 1,600** at month end and on index rebalance days (S, Ops dashboard) |
| **WHO NEED** | To clear each trade break correctly **before the settlement cut-off**, and to send counterparties accurate, specific instructions |
| **TODAY** | A break takes **about 22 minutes** (S, ticket timestamps; *to verify*: includes waiting time, because a ticket closes on the counterparty's reply). Walked SSI case: **about 19–20 minutes of touch time over 6 steps** across four systems plus a search of **40+ overlapping, partly contradictory SOPs** (S, Ops lead; conflicts M, data pack README). "Most of the time isn't thinking. It's tabs." **About 35% are escalated** (S, ticket tags), with **about 7 in 10 corporate-action breaks** escalated at **15–20 senior minutes** each (S, Ops lead) |
| **CAUSING** | **About 6% of breaks are still open after T+2** (S, ageing report). With the shorter cycle, "if it isn't fixed by cut-off, it fails": penalties, a day of funding, client complaints and MD escalations (S, Head of Ops; cost per fail unknown → Finance). Handling costs **about ₹264 a break**, or about ₹7.9 crore a year (A: 22 min × ₹12 / min, illustrative; see [ROI model v1](02-roi-model-v1.md)). Message problems: about 1–2 a month, mostly a wrong template, and today's mailbox cannot show who changed what (S, Compliance) |
| **WE WILL** | Cut the analyst time and escalations it takes to clear routine breaks, so fewer breaks age past T+2. Each break gets its records gathered, the field in dispute named, the governing SOP section cited and a correction or counterparty message proposed. **An analyst reviews and approves every outbound message and every correction.** Analysts keep control. The aim is capacity for hard breaks, **not a headcount cut** |
| **SCOPE IN** | **Break types:** SSI mismatch and missing or wrong allocation first (48% by brief, 55% by Ops lead; S, to count). The other four types get type identification and the cited SOP only. **Systems (read-only):** trade capture, SSI database, confirmation platform and shared mailbox, Ops wiki. **Actions:** read, classify, look up, cite, draft (allowed if logged, S, Compliance). Approved corrections are prepared as lines for the existing 18:00 IST batch file. **Users:** one pilot team on the desk, using the synthetic data pack |
| **SCOPE OUT** | Sending any message or writing any correction without analyst approval. Any autonomous or direct write to Settlement Core, and any new Core API. Changing SSI reference data (the reference data team owns this through a form). Funding or borrow decisions on insufficient-securities breaks (flag only). Deciding corporate-action entitlements. Real client or counterparty data. Rollout beyond the pilot team. Headcount changes. **"Full automation"** is out of scope: the sponsor's real test is "cleared by cut-off", not who clicks send |
| **ASSUMING** | A1 · True **touch time** is materially below 22 min elapsed → split touch from wait time on 5 tickets per type (AI Builder, Day 3). A2 · SSI + allocation is **48–55%** of volume → count in the 300 historical tickets; the ROI uses 48% until then. A3 · Loaded analyst cost is **₹12 / min** (S, illustrative) → Finance. A4 · Tool-drafted plus analyst-approved satisfies four-eyes **for standard messages** (A: Compliance's "first view", not policy) → four-eyes policy extract. A5 · Trades above a high-value threshold (**about ₹5 crore**, A: "don't guess it") need a second human → policy extract. A6 · Analysts will trust proposals that cite the SOP and need few edits → test in the Sprint 2 demo and the Ops lead's 10-break trial. A7 · The synthetic pack (300 tickets, 120 emails, 5,000 trades, 40 SOPs) is representative enough to build and evaluate on |
| **WITHIN** | C1 · **Four-eyes** on every outbound counterparty message and every instruction to Settlement Core (Compliance). C2 · **No autonomous writes** to Settlement Core. It is batch-only: a flat file at **18:00 IST** with a response by **20:00**, and no API (Core owner). C3 · **No SSI change from an email, ever.** A changed SSI needs a callback to a known number (Compliance and Ops lead; two sources). C4 · Insufficient securities: **flag, don't decide** (Ops lead). C5 · A full audit trail of the input, sources, draft, approver, every edit, the final text and timestamps (Compliance). C6 · Data stays in the **approved AWS region**. **SSI account numbers are confidential** and never appear in logs or traces (InfoSec, Compliance). C7 · Counterparty emails are **untrusted input** and may carry forwarded or injected instructions (InfoSec). C8 · Approved platforms and standard integration patterns only (Enterprise architect). C9 · The pilot budget cap is set by the sponsor **after** the cost model (S, Head of Ops) |
| **MEASURED** | See the table below (from the success words; definitions to be finalised in [05-success-criteria.md](../01-discovery/05-success-criteria.md)) |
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

> Earlier draft: [01-discovery/06-problem-statement.md](../01-discovery/06-problem-statement.md) (v1, not in template form). Re-sync it once the client confirms this version.

## Process maps (Increment 1.6 · Day 3)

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

## Documents expected

| File | Increment | Contents |
|------|-----------|----------|
| `01-process-maps.md` | 1.6 | As-is and to-be process maps (Mermaid) |
| `02-roi-model-v1.md` | 1.6 | ROI model with explicit assumptions and a sensitivity line, plus the value narrative |
| `03-token-and-cost-model.md` | 1.7 | Tokens per break estimated by step. Two AWS options costed in the AWS Pricing Calculator. |
| `04-adoption-and-change-plan.md` | Sprint 3 | Impact on each stakeholder, the "analysts keep control" message, rollout and adoption KPIs |
| `05-value-vs-baseline.md` | 4.8 | Before and after against the baseline, measured on the golden set. Cost per break and what drives it. |
| `06-pilot-to-scale-roadmap.md` | 4.8 | Scope, timeline, team and decision points |

## Done when
- **Sprint 1:** the options in [03-options](../03-options/) carry a cost and value rationale that comes from this folder.
- **Sprint 4:** the executive readout uses honest numbers from [06-eval](../06-eval/).
