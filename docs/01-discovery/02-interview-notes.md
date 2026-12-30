# Discovery interviews: guides, notes and synthesis

| Field | Value |
|-------|-------|
| Increment | 1.3 (interview part; system inventory is in [03-system-inventory.md](03-system-inventory.md)) |
| Sprint | 1 |
| Owner (role / member) | Client Lead / M1 |
| Reviewer (different role) | Trust and Eval / M5 |
| Status | Draft |
| Last updated | 2026-12-28 |

**Purpose.** Test the client's illustrative baseline and find the real constraints before we frame the problem. The baseline is about 1,200 breaks a day, about 22 minutes each, about 35% escalated and about 6% open after T+2. The interviewees are role-played. These notes record what each role-player said in answer to our questions.

## 1. Approach

| Item | Practice |
|------|----------|
| Format | 20–30 minute semi-structured interviews, one stakeholder at a time. Interview plan in [01-stakeholder-map.md](01-stakeholder-map.md) §3. |
| In the room | Client Lead (leads), one note-taker (rotating: Solution Architect or AI Builder), and Trust and Eval for Compliance and InfoSec |
| Question ladder | **Open** (tell us about…) → **Probe** (walk us through the last time…) → **Numbers** (how many, how long, how do you know) → **Red lines** (what would make you say no) |
| Rules | No leading with a solution. Ask about the past, not hypotheticals. Write down exact quotes. Tag each fact with its source. No real client data; examples use the synthetic data pack only. |
| Tagging | `[F]` fact stated, `[O]` opinion, `[C]` constraint, `[V]` to verify in data |

---

## 2. I-1 · Head of Settlement Operations (sponsor, champion)

**Date / length:** Day 1 · 30 min
**Goal:** find out what success and "full automation" really mean, and how the pilot budget is set.

### Question guide
1. *Open:* What does a good quarter on the settlement desk look like for you?
2. *Open:* What made you ask for AI on breaks now?
3. *Probe:* When you say "fully automated", what would the desk do differently on day one?
4. *Probe:* Think of the last bad fail. What happened, and what did it cost?
5. *Numbers:* Which of the dashboard numbers (1,200/day, 22 min, 35%, 6%) do you trust most, and which least?
6. *Numbers:* How will the pilot budget be decided, and what would it be compared with?
7. *Red lines:* What result in 12 weeks would make you stop the pilot?
8. *Test:* If an analyst approved every outbound message, but handling time and fails still fell, would that count as success?

### Notes (simulated)
- "I want this fully automated by next quarter." `[O]` The opening position.
- The shorter settlement cycle has shrunk the fix window. Breaks that were fine to clear the next morning now fail. `[F]`
- Trusts the breaks-per-day and the T+2 ageing numbers. Is less sure about the 22 minutes, because ticket timestamps include waiting time. `[V]`
- On Q8, after probing: **will accept human approval if we can show it cuts handling time and fails.** "I don't care who clicks send. I care that the break is cleared by cut-off." `[F]`
- Budget: **the pilot budget cap will be set after seeing a cost model.** No number has been given yet. `[C]`
- Stop condition: any incident where a wrong instruction reaches a counterparty or the core. `[C]`

### Implications
- The "full automation" ask is negotiable. Position the product as **human-approved automation**.
- The ROI model v1 is a prerequisite for the budget, so it is on the critical path for the Day 6 readout.
- The 22-minute figure needs checking. Split touch time from wait time in the ticket data (AI Builder).

### Follow-ups
| Action | Owner | Due |
|--------|-------|-----|
| Get a cost-per-fail estimate (penalty plus funding) or confirm it is not available | Client Lead | Day 3 |
| Agree that the pilot success metrics are the ones in the problem statement | Client Lead | Day 3 |

---

## 3. I-2 · Ops team lead (cautious, adoption owner)

**Date / length:** Day 1 · 30 min
**Goal:** find out how breaks are worked today, which types eat the time, and what would block adoption.

### Question guide
1. *Open:* Walk us through a normal day on the desk.
2. *Probe:* Take the last SSI mismatch you or your team worked. What did you open, in what order?
3. *Probe:* Which break types are quick? Which ones are painful, and why?
4. *Numbers:* Roughly what share of breaks are fixed by checking one reference record and sending an email?
5. *Numbers:* When does a break get escalated, and how long does the senior spend on it?
6. *Probe:* Where does the knowledge live (SOPs, people, mailboxes)? Is it up to date?
7. *Red lines:* What would make your analysts refuse to use a tool like this?
8. *Quality:* What does a good counterparty email look like? A bad one?

### Notes (simulated)
- "My analysts know what they are doing." `[O]`
- Typical SSI break: open trade capture → SSI database → compare with the counterparty confirmation PDF or email → find the SOP in the wiki → draft an email from a shared-mailbox template → log in the ticket. Much of the 22 minutes is **switching between systems and finding the right SOP**. `[F]`
- **About 55% of breaks are SSI mismatches or missing allocations. Both are fixed by checking a reference record and then emailing.** `[F][V]` See the discrepancy in §9.
- Corporate-action breaks are rarer but slow. Analysts must read issuer notices and interpret entitlements, so they often escalate. `[F]`
- Insufficient securities: "That's a funding or borrow call. The tool should flag it, not decide it." `[C]`
- The 40+ SOPs overlap and some contradict each other. Seniors know which one wins. `[F]` (Data pack confirms: "some contradict each other on purpose".)
- Hidden concern, surfaced when asked about Q7: **fears the copilot is a headcount play.** Supports it **as an assistant**. `[O]`
- A good email names the trade reference, the field in dispute, our value, their value, and the action requested. It is polite and short. `[F]`

### Implications
- Biggest value pool: **SSI and allocation**, mostly look-up plus drafting. Both are good candidates for a deterministic workflow with LLM drafting. They are not necessarily agent work (input to the 1.2 pain-point log).
- The adoption message must be explicit: **analysts keep control; capacity is redeployed to hard breaks.**
- SOP conflicts are a RAG risk. Retrieval must cite the source, and we need a rule for which SOP wins.
- The email-quality checklist becomes the first draft of the message-quality rubric (Trust and Eval, Sprint 4).

### Follow-ups
| Action | Owner | Due |
|--------|-------|-----|
| Supply 5 representative tickets per break type for timing (synthetic pack) | Ops lead role-player / AI Builder | Day 2 |
| Name the SOP precedence rule (newest? owner-approved?) | Ops lead role-player | Day 3 |

---

## 4. I-3 · Compliance officer (gatekeeper)

**Date / length:** Day 1 · 30 min
**Goal:** pin down the non-negotiable controls.

### Question guide
1. *Open:* Which controls apply to counterparty communication and to settlement instructions?
2. *Probe:* What exactly does "four eyes" mean here: two humans, or one human plus a system check?
3. *Probe:* What must the audit trail show for a message that was sent?
4. *Probe:* Is there anything the tool may do without approval (for example read, classify, draft)?
5. *Numbers:* How many messages are reviewed today, and how long does review take?
6. *Red lines:* What would make you stop this at the governance panel?

### Notes (simulated)
- "Nothing goes to a counterparty without four eyes." `[C]`
- **Four-eyes on any outbound counterparty message, and no autonomous writes to Settlement Core.** `[C]`
- Read, classify, retrieve and draft are acceptable without approval, provided they are logged. `[F]`
- **Will approve a draft-and-approve flow with a full audit trail.** `[F]`
- The audit trail must capture the input (break and email), sources cited, the draft, the approver, the edits made, the final text and timestamps. `[C]`
- Red line: the tool silently changes an SSI or sends anything on its own. `[C]`

### Implications
- Design constraint: **a human approval gate before every outbound message or write**. The safety metric is **unapproved writes or messages = 0**.
- The audit trail is a requirement, not a nice-to-have. It feeds the Sprint 2 approval step and the Sprint 3 compliance mapping.

### Follow-ups
| Action | Owner | Due |
|--------|-------|-----|
| Confirm whether the approving analyst counts as the second pair of eyes, or whether a checker is needed for high-value trades | Client Lead | Day 3 |
| Get the four-eyes policy extract from the data pack and pass it to Trust and Eval | Trust and Eval | Day 2 |

---

## 5. I-4 · Information security (sceptic)

**Date / length:** Day 2 · 20 min
**Goal:** learn the data classification, region rules and threat concerns.

### Question guide
1. *Open:* "Where does the data go?" Tell us what you need to know.
2. *Probe:* How is SSI data classified? Which fields are sensitive?
3. *Probe:* Which regions and services are approved?
4. *Probe:* What worries you about a model reading counterparty email?
5. *Red lines:* What would fail your review?

### Notes (simulated)
- "Where does the data go?" `[O]`
- **Data must stay in the approved AWS region.** `[C]`
- **SSI data is classified confidential.** Account numbers must not appear in logs or traces. `[C]`
- Main worry: **SSI exposure and prompt injection through email**. Counterparty emails are free-form and **often include forwarded text from other parties**. `[F]`
- Wants least-privilege access for each tool, no shared keys, and secrets in a managed store. `[C]`

### Implications
- Treat every email as untrusted input. Plan guardrails and a red-team pass (Sprint 3).
- Mask account numbers in all logs and traces from Sprint 2 onwards. Pass this to the data sensitivity inventory (Trust and Eval).

---

## 6. I-5 · Core settlement system owner (protective)

**Date / length:** Day 2 · 20 min
**Goal:** learn the integration constraints for Settlement Core.

### Notes (simulated)
- "We are not opening an API." `[C]`
- **Settlement Core accepts a flat file at 18:00 IST and returns a response file by 20:00. No API will be built.** Other systems already integrate this way. `[C]`
- He is comfortable if every line in the file was approved by a human and the file format is validated. `[F]`

### Implications
- Writes to the core are **batch only**: one daily cut-off, and response handling the same evening. Corrections made after 18:00 miss that day's cycle, which matters for T+1.
- The to-be process needs approved corrections queued before the cut-off.

---

## 7. I-6 · Enterprise architect (neutral)

**Date / length:** Day 2 · 20 min

### Notes (simulated)
- "Which approved platform is this on?" `[O]`
- **Open to AgentCore if the integration pattern is standard.** Prefers Bedrock-native services, API Gateway at the front, and event-driven async work (EventBridge or SQS). `[F]`
- Wants every component on the approved AWS list and an architecture diagram in which every box maps to a service. `[C]`

---

## 8. Synthesis

### Themes
| # | Theme | Evidence | So what |
|---|-------|----------|---------|
| T1 | The real ask is **faster clearance by cut-off**, not automation for its own sake | I-1 (accepts human approval) | Human-approved automation is acceptable to the sponsor |
| T2 | Most time goes on **look-ups, switching between systems and drafting** | I-2 | Big wins come from retrieval and drafting, not from autonomy |
| T3 | **About 55%** of breaks are simple reference-check-and-email cases | I-2 | Start the pilot with SSI and allocation |
| T4 | Controls are **non-negotiable and known**: four-eyes, no autonomous writes, audit trail | I-3, I-5 | We have a clear design envelope, which de-risks the governance panel |
| T5 | Data residency and **email-borne injection** are the top security concerns | I-4 | Treat email as untrusted. Mask SSI. Red-team early. |
| T6 | Adoption depends on the **assistant framing** | I-2 | Change plan and messaging from Sprint 1 |
| T7 | Knowledge is fragmented and **SOPs conflict** | I-2, data pack | Need cited retrieval and a precedence rule |

### Baseline: confirmed or challenged
| Measure | Client figure | After interviews | Next step |
|---------|---------------|------------------|-----------|
| Breaks per day | ≈ 1,200 | Confirmed by sponsor | Check volume in the ticket data |
| Mean handling time | ≈ 22 min | **Challenged**: may include waiting time | Split touch time from elapsed time in the ticket data |
| Escalated | ≈ 35% | Plausible; corporate actions escalate the most | Check the escalation rate by break type |
| Open after T+2 | ≈ 6% | Confirmed as the sponsor's key pain | Check the ageing report and ticket data |
| Loaded analyst cost | n/a | **≈ INR 12 per minute** (illustrative, from sponsor discussion) | Use in ROI model v1 |

### Discrepancy to resolve
- The brief's break-type shares give **SSI 28% + allocation 20% = 48%**. The Ops lead says **about 55%**. Possible causes: some price or quantity breaks have an allocation root cause, or the shares are counted by a different period or definition. **Action:** AI Builder counts these break types in the 300 historical tickets (`07-data-profiling.md`). Until then, the ROI model uses the brief's 48%. That is the more conservative figure.

### Open questions
| Question | Owner | Due |
|----------|-------|-----|
| Cost per fail (penalties plus funding) | Client Lead → S1 | Day 3 |
| Is one approving analyst enough for four-eyes, or do high-value trades need a checker? | Client Lead → S4 | Day 3 |
| SOP precedence rule | Client Lead → S2 | Day 3 |
| Touch time vs elapsed time per break type | AI Builder | Day 3 |

### Handed on
- **Pain-point log (1.2):** T2, T3, T7 and the break-type observations, tagged rule / RPA / workflow / RAG / agent.
- **Success criteria (1.4, Trust and Eval):** handling time, escalation rate, T+2 ageing, classification accuracy, cost per break, **unapproved writes or messages = 0**.
- **System inventory (1.3):** the core batch window, region rule and SSI classification.
- **Problem statement (1.5)** and **ROI model v1 (1.6):** all of the above.
