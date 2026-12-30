# 01 · Discovery

Turn a vague ask ("use AI on our breaks") into a measured problem. Test the client's illustrative baseline: about 1,200 breaks a day, about 22 minutes each, about 35% escalated, about 6% still open after T+2.

**Sprint 1 (Days 1–3)** · **Owner:** Client Lead · **Contributors:** AI Builder (data profiling), Trust and Eval (success criteria → metrics) · **Reviewer:** a different role

## Documents expected

| File | Increment | Contents |
|------|-----------|----------|
| `01-stakeholder-map.md` | 1.1 | At least 7 stakeholders, including a champion, a sceptic and a gatekeeper. Influence and interest grid. Interview plan per person. |
| `02-interview-notes.md` | 1.3 | Notes from at least 3 role-played interviews (Head of Ops, Ops lead, Compliance, ...) and a synthesis of the themes |
| `02a-interview-live-notes.md` | 1.3 | Raw live notes (synthetic) from the 3 Day 2 Lab 3 interviews: Head of Settlement Ops, Ops lead, Compliance officer. Facts / assumed / unknown, every number marked S, M or A, quotes, playbacks and success words |
| `03-system-inventory.md` | 1.3 | Trade capture, SSI DB, confirmation platform, Ops wiki, Settlement Core: owner, access method (API or batch), data sensitivity |
| `04-pain-point-log.md` | 1.2 | Every pain point tagged **rule / RPA / workflow / RAG / agent**, with one line of why. At least 2 rejected as agent candidates. Includes the "is it an agent?" screen for the six break types. |
| `05-success-criteria.md` | 1.4 | At least 5 measurable metrics with baseline, target and how each is measured. Covers accuracy, time saved, cost per break and a safety metric (**unapproved writes = 0**). |
| `06-problem-statement.md` | 1.5 | One page: scope in and out, assumptions, constraints, success criteria. Confirmed by the client role-player. |
| `07-data-profiling.md` | Sprint 1 | Profile of the synthetic data pack: break-type mix, quality issues, traps |
| `08-acceptance-behaviours.md` | Sprint 2 | Behaviours agreed with Ops, plus updates from the Ops lead's trial on 10 breaks |

## Done when (Sprint 1 exit gate)
- The client role-player accepts the stakeholder map and the problem statement with measurable success criteria.
