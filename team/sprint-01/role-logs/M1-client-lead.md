# Role log: Sprint 1 · M1 · Client Lead (and covering all roles)

| Field | Value |
|-------|-------|
| Member | M1 Vishwadeep Negi (TL 1), vishwadeep.negi01@eclerx.com |
| Role | Client Lead. Also covered Solution Architect, AI Builder (unassigned), Platform and DevOps, Trust and Eval |
| Sprint | 1 |
| Date | 2026-12-30 (updated 2026-12-31 for Day 4) |

## What I owned
- **Client Lead:** stakeholder map v1.1 (1.1), pain-point log (1.2), interviews and system inventory (1.3), problem statement v1.1 (1.5), process maps, ROI v1.2 and the standalone value narrative (1.6), sprint readout (1.9).
- **Covering, because the members were not available:** token and cost model (1.7) and options matrix + ADR-001 (1.8) for the Solution Architect; data profiling and feasibility spike for AI Builder; success criteria (1.4), eval metric map, data sensitivity inventory and risk register for Trust and Eval; sandbox runbook, budget plan and repo/CI for Platform and DevOps.

## What I decided, and why
- **Pilot slice = SSI + allocation first.** It is 48–55% of volume and follows fixed, rule-driven steps.
- **Recommend option B (workflow + approval gates).** It scored 4.15 against A 3.80 and C 3.10, has the lowest run cost per break, and is the easiest to audit. Option C is kept for corporate actions.
- **ROI uses 48%, not 55%, with 40% contingency on run cost.** Conservative until measured. From v1.2, the prices are real us-east-1 list prices, not teaching numbers.
- **Day 4: `us.*` inference profiles, not `global.*`.** `global.*` is about 9% cheaper, but data could leave the US regions, which breaks the region rule.
- **Day 4: classify on Haiku 4.5, answer and draft on Sonnet 4.5.** Start small for the bounded task (Day 4 rule). Nova Micro would save about $56/month and is kept as a sensitivity row until the golden set can compare them.
- **Nothing is marked Accepted or Confirmed.** No reviewer or client role-player was available, so I did not record a sign-off that did not happen.

## Day 4 (2026-12-31): Try-its and daily assignment, done for every role
- **Try it 1:** the spectrum scan meets its done-when; allocation and insufficient securities were placed lower than first thought ([Try-it log](../../../docs/03-options/04-day4-try-it-log.md)).
- **Try it 2 (AI Builder):** 6 Converse calls on 3 sample breaks. Classify output was about 4× the guess, and the injection in BRK-0007 was not obeyed ([cost model §2a](../../../docs/02-value/03-token-and-cost-model.md)).
- **Try it 3 (Solution Architect):** A/B/C costed on AWS Price List API prices; B ≈ $1,131/month, $0.029 tokens per break. **Calculator share links still pending** (needs a browser).
- **Client Lead:** real run cost in ROI v1.2; payback rerun (4.0 months base); [value narrative](../../../docs/02-value/04-value-narrative.md) written for the sponsor.
- **Platform and DevOps:** the budget alarm is still not created (pending M1 / eClerx IT).

## What I merged (PR links)
- Sprint 1 deliverables PR from branch `sprint-01-deliverables` → `main` (link added when the PR is opened). No cross-role reviewer was available.

## What I would change
- Get the team's availability confirmed on Day 1, before the role mapping. Recruit at least one reviewer per sprint.
- Run the first Converse call on Day 2, as planned, so the token model uses measured counts. (Done on Day 4; measuring earlier would have caught the verbose classify output sooner.)
