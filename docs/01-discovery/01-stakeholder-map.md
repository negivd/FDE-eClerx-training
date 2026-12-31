# Stakeholder map v1

| Field | Value |
|-------|-------|
| Increment | 1.1 |
| Sprint | 1 |
| Owner (role / member) | Client Lead / M1 Vishwadeep Negi |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 (Trust and Eval M4 not available) |
| Status | Draft |
| Last updated | 2026-12-30 (v1.1: stakeholders added from the Day 2 live notes) |

**Purpose.** Show who at Northbridge Securities (fictional) can make the Settlement Desk Copilot (SDC) succeed or stop it, what each person needs before saying yes, and how we will engage them in discovery (Days 1–2).

## 1. Stakeholders

| # | Stakeholder | Role in the decision | What they care about | Stance (today) | Opening line | Influence | Interest | What they need to say yes | Risk if ignored |
|---|-------------|----------------------|----------------------|----------------|--------------|-----------|----------|---------------------------|-----------------|
| S1 | **Head of Settlement Operations** | Sponsor, budget owner. **Champion** | Fewer fails, lower cost per break, no new risk | Champion, but wants "full automation" | "I want this fully automated by next quarter." | High | High | A credible cut in handling time and fails, a cost per break, a pilot budget cap | Sponsor expectations don't match what we can safely deliver. The pilot looks like a failure even if it works. |
| S2 | **Ops team lead** | Runs the analysts. Decides whether the desk actually adopts it | Analysts stay in control; quality of counterparty messages | Cautious, worried about adoption | "My analysts know what they are doing." | Medium | High | The tool is an assistant, not a headcount cut. Analysts can edit or reject everything. | Quiet non-adoption, and the value case never materialises |
| S3 | **Settlement analysts** (end users) | Daily users. Source of the golden set and acceptance behaviours | Less time on look-ups and emails, fewer escalations, no blame for bot errors | Unknown, likely mixed | n/a (via S2) | Low | High | It saves them time on real breaks, cites the SOP, and is easy to override | We build for the wrong workflow. Trust collapses after the first bad draft. |
| S4 | **Compliance officer** | Approves any outbound or write path. **Gatekeeper** | Four-eyes on outbound messages, full audit trail | Gatekeeper | "Nothing goes to a counterparty without four eyes." | High | Medium | A draft-and-approve flow, an immutable log of who approved what, and no autonomous writes | The pilot is blocked at the governance panel (Sprint 3) |
| S5 | **Enterprise architect** | Platform and integration standards | Fit with approved platforms; standard integration pattern | Neutral, asks about standards | "Which approved platform is this on?" | Medium | Medium | AWS-native, approved services (Bedrock, AgentCore) and a standard integration pattern | Architecture rejected late, forcing a re-platform |
| S6 | **Information security** | Data, access and threat sign-off. **Sceptic** | Data classification, access, prompt injection | Sceptic | "Where does the data go?" | High | Medium | Data stays in the approved region, SSI stays confidential, least privilege, injection defences tested | Security veto; risk of an SSI exposure incident |
| S7 | **Core settlement system owner** | Owns Settlement Core (legacy, no API) | Nothing writes into the core without control | Protective of the legacy system | "We are not opening an API." | High | Low | We use the existing batch-file pattern, never a new API, and a human approves every batch line | Integration blocked; no to-be process for writes |
| S8 | **Counterparty operations** (external) | Receives our messages | Clear, correct, polite messages | Not in the room; affected by outputs | n/a | Low | Low | Messages that are accurate, specific and professional | Relationship damage, slower affirmations, reputational risk |
| S9 | **COO** (Sprint 4 executive audience) | Final go / no-go on pilot-to-scale | Value vs cost, risk in plain language | Not yet engaged | n/a | High | Low (today) | Before and after numbers against baseline, cost per break, risks and controls | Pilot stalls at the scale decision |
| S10 | **Finance business partner** | Owns the cost per fail and the loaded analyst cost | Real numbers behind the value case | Not yet engaged | n/a | Medium | Low | A cost model that uses Finance's figures | ROI challenged at the budget decision |
| S11 | **Reference data team** | Owns SSI changes (through a form) | SSI records stay correct; no back-door changes | Unknown | n/a | Medium | Medium | The copilot never edits SSI. It routes change requests to their form | SSI integrity incident |
| S12 | **Funding / securities-lending desk** | Decides insufficient-securities breaks | Clean, early alerts | Unknown | n/a | Medium | Medium | "Flag, don't decide": alerts with the facts gathered | Wrong funding decisions blamed on the tool |
| S13 | **Records management** | Audit-log retention | Retention period and immutability | Unknown | n/a | Medium | Low | Retention matches the trade record; WORM storage if required | Audit trail fails a regulatory check |
| S14 | **AI governance panel** (Sprint 3) | Approves the pilot from an AI-risk view | Human oversight, explainability | Not yet engaged | n/a | High | Low | Four-eyes evidence, eval results, threat model | Pilot blocked at the Sprint 3 panel |

**Added in v1.1** (from the [Day 2 live notes](02a-interview-live-notes.md#new-stakeholders-surfaced-update-01-stakeholder-mapmd)): S10–S14. They are not yet on the grid. Place them at Sprint 2 planning.

**Roles required by acceptance criteria:** champion = S1, sceptic = S6, gatekeeper = S4.

## 2. Influence and interest grid

```mermaid
quadrantChart
    title Stakeholder influence vs interest (Sprint 1)
    x-axis Low interest --> High interest
    y-axis Low influence --> High influence
    quadrant-1 Manage closely
    quadrant-2 Keep satisfied
    quadrant-3 Monitor
    quadrant-4 Keep informed
    Head of Settlement Ops: [0.90, 0.92]
    Compliance officer: [0.62, 0.85]
    Information security: [0.55, 0.80]
    Core system owner: [0.25, 0.75]
    COO: [0.20, 0.90]
    Enterprise architect: [0.45, 0.45]
    Ops team lead: [0.85, 0.45]
    Settlement analysts: [0.88, 0.20]
    Counterparty ops: [0.15, 0.15]
```

| Quadrant | Stakeholders | Engagement approach |
|----------|--------------|---------------------|
| Manage closely (high influence, high interest) | S1 Head of Ops, S4 Compliance, S6 InfoSec | Interview in person on Days 1–2, show them each draft, and check in at every sprint review |
| Keep satisfied (high influence, low interest) | S7 Core owner, S9 COO | One short meeting on the constraint we will respect. A short written summary before decisions. |
| Keep informed (lower influence, high interest) | S2 Ops lead, S3 Analysts | Co-design the workflow. The analysts provide test breaks. Demo early and often. |
| Monitor | S5 Enterprise architect, S8 Counterparty ops | S5: architecture check-in in Sprint 2. S8: represented by message-quality rubric. |

> S5 sits on the boundary of "keep satisfied". Move him up if the platform question becomes contentious.

## 3. Interview plan per person

| Stakeholder | Interview | When | Objective | Key questions (summary) | Evidence we want |
|-------------|-----------|------|-----------|-------------------------|------------------|
| S1 Head of Ops | I-1 (30 min) | Day 1 | Find out what "success" and "full automation" really mean. Find the budget logic. | What does a good quarter look like? What would you accept short of full automation? How is the pilot budget set? | Agreed target metrics; the budget-cap process; the tolerance for human approval |
| S2 Ops lead | I-2 (30 min) | Day 1 | Find out how breaks are worked today and which break types eat time. Surface adoption fears. | Walk us through your last SSI break. Which types are simple, and which are painful? What would make your analysts refuse to use this? | Break-type time split; adoption risks; acceptance behaviours |
| S4 Compliance | I-3 (30 min) | Day 1 | Pin down the non-negotiable controls | What exactly needs four eyes? What must the audit trail show? Can a drafted message be approved by one analyst plus the tool? | Four-eyes rule wording; audit-trail fields; red lines |
| S6 InfoSec | I-4 (20 min) | Day 2 | Learn the data classification, region and threat concerns | Where must data stay? How is SSI data classified? What worries you about LLMs reading email? | Region rule; SSI classification; injection concern |
| S7 Core owner | I-5 (20 min) | Day 2 | Learn the integration constraints | How do other systems integrate today? What are the cut-off times? | Batch pattern; cut-off and response window |
| S5 Enterprise architect | I-6 (20 min) | Day 2 | Learn the approved platforms and patterns | Which platforms are approved? What integration patterns are standard? | Platform shortlist; pattern rules |
| S3 Analysts | Shadowing (via S2) | Day 2 (team time) | Observe real handling steps | Time each step on 3–5 tickets from the synthetic data pack | Step-level timings for the as-is process map (1.6) |
| S9 COO | None in Sprint 1 | Sprint 4 | n/a | n/a | Briefed through the S1 sprint-review readout |
| S8 Counterparty ops | None (external) | n/a | n/a | n/a | Use the synthetic email set to build a message-quality rubric |

Interview guides and notes are in [02-interview-notes.md](02-interview-notes.md).

## 4. Engagement strategy and key messages

- **S1 (champion):** reframe "full automation" as **human-approved automation**: the copilot does the look-ups, cites the SOP and drafts the message, and an analyst approves. The pitch is faster clearance and fewer fails, without new risk. Explaining when *not* to use an agent is part of the value story.
- **S2 / S3 (users):** say it plainly: "**analysts keep control**". The copilot is an assistant that frees capacity for hard breaks. It is not a headcount play. Involve analysts in the golden set and the acceptance behaviours.
- **S4 (gatekeeper):** design the draft-and-approve flow and the audit trail with Compliance, not for Compliance. Show the approval step pausing the graph in the Sprint 2 demo.
- **S6 (sceptic):** lead with data residency, SSI masking in logs and traces, least privilege and a red-team plan for email-borne injection.
- **S7 (protective):** commit early to **no new API**. We'll use the existing batch-file pattern, with human-approved lines.
- **S9 (exec):** keep a running before-and-after and a cost-per-break line from Sprint 1 onwards, so the Sprint 4 readout has no surprises.

## 5. Open items

| Item | Owner | Due |
|------|-------|-----|
| Confirm analysts can be shadowed (role-play) or use ticket timestamps instead | Client Lead | Day 2 |
| Confirm the COO's decision criteria through S1 | Client Lead | Sprint 2 |
| Map stakeholders to the Sprint 3 review panels (security, architecture, AI governance) | Client Lead + Solution Architect | Sprint 3 |
