# Day 4 Try-it log: spectrum, token model, first estimate

| Field | Value |
|-------|-------|
| Increment | 1.7 (feeds 1.8) |
| Sprint | 1 |
| Owner (role / member) | Solution Architect / M2 Tejas Gangole (not available). Prepared by M1 |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft |
| Last updated | 2026-12-31 |

> Prepared by Vishwadeep Negi (M1). Team members were not available in Sprint 1, so M1 ran all three Try-it tasks and the daily assignment for every role.

This file records each Day 4 Try-it against its "done when" rule. It links to the documents that hold the work rather than copying them.

## Try it 1: place the six break types (15 min)

**Output:** [01-solution-spectrum-scan.md §2](01-solution-spectrum-scan.md#2-six-break-types-on-the-spectrum)

| Done-when check | Status |
|-----------------|--------|
| Six break types listed with their share of breaks | ✅ 28 / 20 / 17 / 15 / 9 / 11% |
| Input marked: structured fields or free text | ✅ "Input" column (corporate actions = free-text notices; the rest are structured fields) |
| Path marked: fixed steps or a search | ✅ "Path" column (only corporate actions vary) |
| Lowest rung that could work, with a one-line reason | ✅ 4 × Workflow (rung 3), 1 × Rule inside the workflow, 1 × KB / RAG (rung 2) |
| At least one placed **lower than the team first thought** | ✅ **Allocation:** first assumed to need an LLM, but it is a rule step plus a drafted chaser. **Insufficient securities:** an alert rule, no model |
| The placement we are least sure of | ✅ **Corporate actions:** RAG plus the analyst now; an agent (rung 4) only if SC2 doesn't move |

## Try it 2: a token model for one break (15 min)

**Chosen option:** B (deterministic workflow). **Output:** [token and cost model v1.1 §1–§2a](../02-value/03-token-and-cost-model.md).

| Done-when check | Status |
|-----------------|--------|
| The model steps for one break are listed | ✅ classify (Haiku 4.5) → answer from SOPs (Sonnet 4.5) → draft (Sonnet 4.5, 60%) |
| Input and output tokens for each step, with a source | ✅ C5–C7, each marked M / A with its source |
| The share of breaks that use each step | ✅ 100% / 100% / 60% |
| Each step priced and added up; × 1,200/day × 22 days | ✅ **$0.029 per break in tokens; $1,131/month all-in** |
| Seat holder reads **real token counts** from a model call | ✅ 6 Converse calls on BRK-0001, BRK-0003 and BRK-0007 (§2a). Classify 463–581 in / 175–213 out; draft 593–604 in / 245–300 out |

**What surprised us:** classify output is about 4× the guess (the model writes a full `next_step` sentence). We will cap it.

## Try it 3: your first estimate (15 min)

**Output:** [token and cost model v1.1 §3–§8](../02-value/03-token-and-cost-model.md#6-compare)

| Option | Per month | Per year | Variable per break | All-in per break | Calculator link |
|--------|-----------|----------|--------------------|------------------|-----------------|
| A. Knowledge-base copilot | $1,417 | ≈ $17,000 (₹14.5 lakh) | $0.040 (₹3.4) | $0.054 (₹4.6) | TODO (M2) |
| **B. Deterministic workflow** | **$1,131** | **≈ $13,580 (₹11.5 lakh)** | **$0.029 (₹2.4)** | **$0.043 (₹3.6)** | TODO (M2) |
| C. Agent with approval (rough) | $2,383 | ≈ $28,600 (₹24.3 lakh) | $0.065 (₹5.5) | $0.090 (₹7.7) | n/a |

| Done-when check | Status |
|-----------------|--------|
| One estimate for each of two options | ✅ A and B (C as a rough third) |
| Token volumes from Try it 2 entered | ✅ §3, §4 |
| Fixed lines added (vector store, workflow, logs) | ✅ C9, C10 and C12, priced from the AWS Price List API |
| Total per month and per year noted | ✅ |
| Variable cost per break computed | ✅ |
| The three least certain inputs listed | ✅ retrieved SOP size, vector-store floor, draft share ([§7a](../02-value/03-token-and-cost-model.md#7a-the-three-least-certain-inputs-try-it-3-step-6)) |
| **One calculator link per option** | ⏳ **Pending.** The figures use the same AWS price list as the calculator, but the share links need M2 in a browser (click steps in §8) |

## Daily assignment, Day 4 (per role)

| # | Role | Task | Status |
|---|------|------|--------|
| 01 | Client Lead | Put the real run cost into ROI v1 and rerun payback | ✅ [ROI v1.2](../02-value/02-roi-model-v1.md): payback 4.0 months base; [value narrative](../02-value/04-value-narrative.md) |
| 02 | Solution Architect | Finish both calculator estimates and the compare table | ⚠️ Compare table done on real prices; **share links pending** (M2) |
| 03 | AI Builder | Seat holders measure tokens on three sample breaks | ✅ Done by M1 (§2a of the cost model; [runbook §2.4](../07-runbook/01-environments-and-sandbox.md#24-evidence-fill-in)) |
| 04 | Platform and DevOps | Budget alarm and tag plan for the sandbox | ⚠️ Tag plan and click steps in the [runbook §3](../07-runbook/01-environments-and-sandbox.md#3-budget-and-cost-alarm-platform-and-devops-day-4-spend-guardrails); **budget not yet created** |
| 05 | Trust and Eval | Add cost per break to the criteria sheet with a target | ✅ SC7 (≤ ₹220) and SC8 (≤ ₹5) in [success criteria](../01-discovery/05-success-criteria.md); SC8 estimate updated to ₹2.4 |
| 06 | Everyone | Role log, and read the three options once more | ✅ [M1 role log](../../team/sprint-01/role-logs/M1-client-lead.md). Other members not available |

## Quiz answers (team learning notes)

| # | Topic | Answer | Why |
|---|-------|--------|-----|
| 1 | Lowest rung for SOP answers, no actions | **B** managed KB with citations | Rung 2 meets the need; nothing to orchestrate |
| 2 | Strongest reason to build | **B** batch-only core, no product fits | Integration and control are the real reasons to build |
| 3 | Not an agent | **A** compare SSI on file vs confirmation | Structured fields, fixed path: a rule |
| 4 | 4,000 in / 400 out at $3 / $15 | **A** about $0.018 | 0.012 + 0.006 |
| 5 | Pick a model for six fixed labels | **B** smallest model on real examples, move up only if it fails | Start small; let the eval set decide |
| 6 | Best batch candidate | **B** the nightly re-score of closed breaks | Nobody is waiting for it |
| 7 | Monthly run cost, not build | **B** tokens used when analysts handle breaks | It scales with volume every month |
| 8 | What to do with each calculator input | **B** write it down as an assumption with its source | So a reader can check and rerun it |

**Quick check:** (1) SaaS, managed AWS, workflow, agent framework, custom. (2) The path is known; errors are costly or it must be auditable. (3) In × in-price + out × out-price. (4) Generating each output token is a full sequential model step, while input is processed in parallel. (5) Nightly re-scoring, evals, quality reports. (6) Nobody can check or rerun it, so it can't be trusted or defended.
