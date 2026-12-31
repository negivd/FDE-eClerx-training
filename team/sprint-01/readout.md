# Sprint 1 readout: 10 minutes to the sponsor (Head of Settlement Operations)

Presenter: M1 Vishwadeep Negi (Client Lead). Team members were not available in Sprint 1, so M1 presents for the team.

| Min | Section | Say | Evidence |
|-----|---------|-----|----------|
| 0–1 | **Today** | "Your desk clears about 1,200 breaks a day at about 22 minutes each: 440 analyst-hours, about ₹7.9 crore a year. About 35% are escalated and about 6% are still open after T+2." | [Problem statement](../../docs/01-discovery/06-problem-statement.md) |
| 1–3 | **What we heard** | "Most of the time isn't judgement, it's tabs and finding the right SOP. You told us: *'I don't care who clicks send. I care that the break is cleared by cut-off.'* Compliance needs four-eyes and a full audit trail. The core takes a batch file at 18:00, and there's no API." | [Interview notes](../../docs/01-discovery/02-interview-notes.md), [system inventory](../../docs/01-discovery/03-system-inventory.md) |
| 3–4 | **Not everything needs an agent** | "Five of the pain points we found are rules, timers or human decisions. 91% of volume fits a fixed path." | [Pain-point log](../../docs/01-discovery/04-pain-point-log.md) |
| 4–6 | **The change** | "Start with SSI and allocation breaks. The copilot gathers the records, names the field in dispute, cites the SOP and drafts the message or batch line. **An analyst approves every message and every write.** Analysts keep control: this is capacity for hard breaks, not a headcount cut." | [Process maps](../../docs/02-value/01-process-maps.md) |
| 6–8 | **Options and cost** | "We compared a knowledge-base assistant, a fixed workflow and an agent. We recommend the **workflow (option B)**: the cheapest at about ₹3.6 a break to run (real AWS prices), the easiest to audit, and it does the drafting. We would pick the agent only for corporate actions, later." | [Matrix](../../docs/03-options/03-options-tradeoff-matrix.md), [cost model](../../docs/02-value/03-token-and-cost-model.md), [Try-it log](../../docs/03-options/04-day4-try-it-log.md) |
| 8–9 | **Proof** | "We already ran the first model calls: 3 of 3 sample breaks were triaged correctly, and the copilot refused a malicious email. We will measure touch minutes (22 → ≤ 15), escalations (35% → ≤ 25%), open after T+2 (6% → ≤ 4%), triage accuracy (≥ 92%), cost per break (₹264 → ≤ ₹220), and **unapproved writes: zero, always**." | [Success criteria](../../docs/01-discovery/05-success-criteria.md) |
| 9–10 | **Ask** | "Confirm the problem statement and criteria today. Base case: about ₹2.1 crore a year net on about ₹70 lakh one-off, payback in about 4 months, break-even at about 1 minute saved per break. We ask you to set the pilot budget cap (about ₹70 lakh one-off + up to ₹30 lakh a year to run) and give us a Finance contact for the real cost per fail." | [ROI v1.2](../../docs/02-value/02-roi-model-v1.md), [value narrative](../../docs/02-value/04-value-narrative.md) |

**Likely objections and answers**
- *"Why not full automation?"* A single wrong instruction ends the pilot (your stop rule). Approval costs about 6–8 minutes and keeps four-eyes intact. The routine work is still automated.
- *"Are these numbers real?"* They are illustrative and marked S/M/A. The 22 minutes includes waiting time, so we will measure touch time on the ticket data. Even at 16 minutes, the base case still nets about ₹1.6 crore. The run-cost figures already use real AWS list prices and measured token counts.

Outcome and changes requested: *to be recorded after the readout.*
