# Pain-point log and "is it an agent?" screen

| Field | Value |
|-------|-------|
| Increment | 1.2 |
| Sprint | 1 |
| Owner (role / member) | Client Lead / M1 Vishwadeep Negi |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft |
| Last updated | 2026-12-30 |

> Prepared by Vishwadeep Negi (M1). Team members were not available in Sprint 1.

**Purpose.** List each pain we heard, size it, and tag it with the **lowest rung that works** (Day 1 ladder: rule → RPA → workflow → LLM step / RAG → agent). Each rung up costs more and is harder to test, so we only climb when the rung below cannot do the job. Sources are the [interview notes](02-interview-notes.md) and [live notes](02a-interview-live-notes.md). Markers: S said · M measured · A assumed.

## 1. Pain-point log

| # | Pain point | Size (marker) | Who feels it | Tag | Why (one line) |
|---|-----------|---------------|--------------|-----|----------------|
| P1 | Switching between 4 systems to gather trade, SSI and confirmation data ("it's tabs") | About 6–9 of the 19–20 touch min on an SSI break (S, Ops lead) | Analysts | **Workflow** | The look-up path is known in advance: trade → SSI → confirmation. Fixed steps, read-only calls |
| P2 | Finding the right SOP among 40+ that overlap and contradict | About 5 min per break (S) | Analysts, seniors | **RAG** | Needs language understanding over documents, with a citation. Plus a **precedence rule** (a rule) for conflicts |
| P3 | Comparing our SSI with the counterparty's SSI | Part of P1 (S) | Analysts | **Rule** | Field-by-field comparison of structured values. No language needed. ❌ *Rejected as an agent candidate* |
| P4 | Drafting counterparty emails from stale templates | About 4 min per break (S); 1–2 wrong-template incidents a month (S, Compliance) | Analysts, Compliance | **LLM step in a workflow** | Language generation in a fixed format (the Ops lead's 5-line format). A human approves |
| P5 | Chasing unmatched confirmations up to 3 times a day | About 12 min of touch over 6 h of waiting (S) | Analysts | **Workflow / RPA** | A repetitive, timed follow-up. A scheduler plus a drafted chaser. ❌ *Rejected as an agent candidate* |
| P6 | Missing allocations on block trades | 20% of breaks (brief) | Analysts | **Rule + workflow** | Block quantity vs allocation sum is deterministic. Chasing the investment manager is a template. ❌ *Rejected as an agent candidate* |
| P7 | Price/quantity differences: is it within tolerance? | 17% of breaks (brief) | Analysts, traders | **Rule + LLM explanation** | Tolerance is a rule. An LLM only explains the result to the analyst |
| P8 | Corporate-action entitlements (splits, dividends, mergers) | 9% of breaks; about 70% escalate (S) | Seniors | **RAG-heavy, possibly agent (later)** | The path varies with each notice. Reading free-text issuer notices needs language skills, and analyst judgement stays |
| P9 | Insufficient securities | 11% of breaks (brief) | Funding desk | **Rule (alert) + human decision** | "Flag it, don't decide it" (S, Ops lead). ❌ *Rejected as an agent candidate: the decision is human* |
| P10 | Escalations cost 15–20 senior minutes | About 35% of breaks (S) | Seniors | **Workflow (escalation pack)** | Pre-gathered sources and a cited SOP shorten the senior's review |
| P11 | The audit trail can't show who changed what | 1–2 issues a month (S, Compliance) | Compliance | **Workflow (logging)** | An immutable step log is engineering, not AI |
| P12 | Counterparty emails carry forwarded or injected instructions | Seen in the pack (M, `EM-0002`) | InfoSec | **Guardrail (rule + model check)** | Must be blocked, not "handled" by an agent. ❌ *Rejected as an agent candidate* |
| P13 | Corrections must reach the 18:00 IST batch | One cut-off a day (S, Core owner) | Analysts, Core owner | **Workflow (batch builder)** | A fixed file format at a fixed time |
| P14 | Ticket elapsed time hides touch time | 22 min elapsed vs about 19–20 touch (S) | Sponsor | **Rule (data analysis)** | Timestamp arithmetic. No AI needed |

**Rejected as agent candidates: P3, P5, P6, P9, P12.** That is five, above the minimum of 2.

## 2. "Is it an agent?" screen: six break types

| Break type | Share | Input | Path | Lowest rung that works | Agent? | Reason |
|------------|-------|-------|------|------------------------|--------|--------|
| SSI mismatch | 28% | Structured fields + sometimes a free-text email | Fixed: look up, compare, draft | **Workflow + LLM drafting + human approval** | ❌ No | Deterministic look-up. The LLM is only for the message. No SSI change from email |
| Missing or wrong allocation | 20% | Structured | Fixed | **Rule + workflow** | ❌ No | The allocation logic is deterministic |
| Price or quantity mismatch | 17% | Structured | Fixed | **Rule + LLM explanation** | ❌ No | The comparison is rule-based. The explanation helps the analyst |
| Unmatched confirmation | 15% | Status field | Fixed, timed | **Workflow / RPA chase** | ❌ No | A repetitive follow-up |
| Corporate-action impact | 9% | Free-text notices | Varies by event | **RAG-heavy. Agent is a candidate later** | ⚠️ Maybe (Sprint 2+) | The path varies with the notice, but entitlement judgement stays human |
| Insufficient securities | 11% | Structured | Fixed alert | **Rule (alert) + human decision** | ❌ No | Funding and borrow decisions are human |

**Conclusion.** 91% of volume is handled at or below the "LLM step in a workflow" rung. Only corporate actions (9%) might justify an agent, and that is outside the Sprint 1 pilot slice. This feeds the [options matrix](../03-options/03-options-tradeoff-matrix.md). The sponsor's "full automation" wish tests whether we can explain when **not** to use an agent.

## 3. Day 1 six tests applied to the pilot slice (SSI + allocation)

| Test | Result | Evidence |
|------|--------|----------|
| 1 · Language or variety | ✅ Partly: emails and SOPs are free text | I-2, I-4 |
| 2 · Volume | ✅ About 576–660 breaks a day (48–55% of 1,200) | Brief; S, Ops lead |
| 3 · Reachable data | ✅ Read-only REST and S3 files. Core is batch-only | [System inventory](03-system-inventory.md) |
| 4 · Tolerable errors | ✅ Only if a human approves. A wrong instruction is the stop condition | S, Head of Ops |
| 5 · A person decides | ✅ The analyst approves (four-eyes) | S, Compliance |
| 6 · Measurable | ✅ See [success criteria](05-success-criteria.md) | 1.4 |

## 4. Day 1 "Try it 3": spot the false AI use case (settlements asks)

| Ask | Lowest rung | One-line reason |
|-----|-------------|-----------------|
| Flag trades over a limit for senior approval | Rule | Fixed threshold on a clean field |
| Copy settlement status from a portal into a tracker each morning | RPA | No API, stable screens |
| Route each break to a team by its cause code | Workflow | Known steps and branches on a coded field |
| Read custodian messages and say why a trade failed | LLM step in a workflow | One step needs language |
| Investigate a break across three systems and draft the chase | Agent (with approval), **or** a workflow if the path is fixed | Only an agent if the path really varies |
| Predict which trades will fail tomorrow | **Not GenAI**: a classical ML model on historical data | False AI use case for an LLM. It is a prediction problem with a precision/recall trade-off |
