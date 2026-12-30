# Token and cost model v1

| Field | Value |
|-------|-------|
| Increment | 1.7 |
| Sprint | 1 |
| Owner (role / member) | Solution Architect / M2 Tejas Gangole (not available). Prepared by M1 |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft: **prices are Day 4 teaching numbers until the Pricing Calculator links are added** |
| Last updated | 2026-12-30 |

> Prepared by Vishwadeep Negi (M1) on behalf of the Solution Architect, as members were not available in Sprint 1.

**Purpose.** Estimate what one break costs to handle in model tokens, **by step, not by feel**, then cost two AWS options (A and B) as the Day 4 method asks, with C roughly for the trade-off matrix. A reader can rerun the model: inputs are at the top, results below. Cost of a call = input tokens × input price + output tokens × output price. Markers: **S** said · **M** measured · **A** assumed · **P** placeholder (replace from the calculator).

## 1. Assumptions

| ID | Input | Value | Source / marker |
|----|-------|-------|-----------------|
| C1 | Volume | 1,200 breaks/day × 22 working days = **26,400 breaks/month** | Brief baseline (S) |
| C2 | Small model price (classify, extract) | $0.50 in / $2.00 out per 1M tokens | **P**: Day 4 teaching number |
| C3 | Large model price (answer, draft) | $3.00 in / $15.00 out per 1M tokens | **P**: Day 4 teaching number |
| C4 | Option A usage | 3 questions per break for 80% of breaks; 3,500 in / 300 out per question (large) | A (Day 4 demo) |
| C5 | Option B classify | 1,500 in / 50 out, every break (small) | A: instructions 500 + break 500 + labels/examples 500 |
| C6 | Option B answer (SOP-grounded resolution) | 4,000 in / 400 out, every break (large) | A: instructions 500 + break 500 + retrieved SOP 3,000 |
| C7 | Option B draft (counterparty message) | 1,800 in / 350 out, **60%** of breaks (large) | A: not every break needs a message (about 400 messages/day, S, Compliance → 33%; 60% is conservative) |
| C8 | Option C agent loop | Classify as C5 + about 4 large tool-loop calls averaging 3,000 in / 250 out + draft as C7 | A: history grows each turn; step budget 12 (`SDC_MAX_AGENT_STEPS`) |
| C9 | Vector store floor (knowledge base) | $500/month, all options | **P**: OpenSearch Serverless vs S3 Vectors decided in 2.3 |
| C10 | Workflow service (Step Functions Standard) | About 10 transitions × 26,400 = 264k → about $7/month | A at $0.025 per 1,000 transitions (**P**) |
| C11 | AgentCore runtime, memory, gateway (C only) | $300/month | **P** |
| C12 | Logs and monitoring (CloudWatch, traces) | $50/month | **P** |
| C13 | FX rate | ₹85 per US$ | A |
| C14 | Contingency on uncertain lines | 40% on run cost (no lower rung was tested) | Day 4 rule: state the percentage |

## 2. Steps: tokens per break

| Option | Step | Model | In tokens | Out tokens | Share of breaks | Weighted in / out per break |
|--------|------|-------|-----------|------------|-----------------|------------------------------|
| A | Analyst question × 3 | Large | 3,500 | 300 | 80% | 8,400 / 720 |
| B | Classify | Small | 1,500 | 50 | 100% | 1,500 / 50 |
| B | Answer from SOPs | Large | 4,000 | 400 | 100% | 4,000 / 400 |
| B | Draft message | Large | 1,800 | 350 | 60% | 1,080 / 210 |
| C | Classify | Small | 1,500 | 50 | 100% | 1,500 / 50 |
| C | Tool loop × 4 | Large | 12,000 | 1,000 | 100% | 12,000 / 1,000 |
| C | Draft message | Large | 1,800 | 350 | 60% | 1,080 / 210 |

## 3. Option A: knowledge-base copilot (monthly)

| Line | Monthly quantity | Monthly cost |
|------|------------------|--------------|
| Questions | 63,360 | n/a |
| Input tokens, large model | 221.8M | $665 |
| Output tokens, large model | 19.0M | $285 |
| Vector store floor (C9) | placeholder | $500 |
| Logs (C12) | placeholder | $50 |
| **Total** | | **≈ $1,500 / month** |

Pricing Calculator link: `TODO (Solution Architect): paste the saved estimate link`

## 4. Option B: deterministic workflow with LLM steps (monthly)

| Line | Monthly quantity | Monthly cost |
|------|------------------|--------------|
| Classify, small model | 39.6M in, 1.3M out | $22 |
| Answer, large model | 105.6M in, 10.6M out | $475 |
| Draft, large model | 28.5M in, 5.5M out | $169 |
| Vector store floor (C9) | placeholder | $500 |
| Step Functions (C10) | 264k transitions | $7 |
| Logs (C12) | placeholder | $50 |
| **Total** | | **≈ $1,223 / month** |

Pricing Calculator link: `TODO (Solution Architect): paste the saved estimate link`

## 5. Option C: agent with approval gate (rough, for the matrix only)

| Line | Monthly quantity | Monthly cost |
|------|------------------|--------------|
| Classify, small model | 39.6M in, 1.3M out | $22 |
| Tool loop, large model | 316.8M in, 26.4M out | $1,346 |
| Draft, large model | 28.5M in, 5.5M out | $169 |
| Vector store floor (C9) | placeholder | $500 |
| AgentCore (C11) | placeholder | $300 |
| Logs (C12) | placeholder | $50 |
| **Total** | | **≈ $2,387 / month** |

## 6. Compare

| | Option A | Option B | Option C |
|---|---|---|---|
| Model tokens / month | $950 | $666 | $1,537 |
| Fixed lines / month | $550 | $557 | $850 |
| **Total / month** | **$1,500** | **$1,223** | **$2,387** |
| Total / year | ≈ $18,000 (₹15.3 lakh) | ≈ $14,700 (₹12.5 lakh) | ≈ $28,600 (₹24.3 lakh) |
| **Variable (token) cost per break** | $0.036 (₹3.1) | **$0.025 (₹2.1)** | $0.058 (₹4.9) |
| All-in run cost per break | $0.057 (₹4.8) | $0.046 (₹3.9) | $0.090 (₹7.7) |
| Drafts messages? | No | Yes, with approval | Yes, with approval |
| With 40% contingency (C14), per year | ₹21.4 lakh | **₹17.5 lakh** | ₹34.1 lakh |

**Reading.** On these assumptions **B costs less than A and does more**, because A pays a large model three times per break for questions, while B makes one grounded answer call. C costs about twice B, mostly from the tool loop. At every option, **run cost is under ₹8 per break against ₹264 of analyst time**, so run cost is not the deciding factor. Fit, control and auditability are ([options matrix](../03-options/03-options-tradeoff-matrix.md)).

## 7. Sensitivity (Option B, one input at a time)

| Change | Effect / month | New total |
|--------|----------------|-----------|
| Base case | n/a | $1,223 |
| Classify on the large model | +$116 | $1,339 |
| Retrieved SOP text doubles (3,000 → 6,000 tokens) | +$317 | $1,540 |
| Prompt cache on a 2,000-token static prefix (instructions + policy) | −$143 | $1,080 |
| 30% of calls move to batch inference (nightly re-scoring, evals) | −$100 | $1,123 |
| Volume doubles (month-end peaks of about 1,600/day sustained) | +$666 | $1,889 |
| Draft share drops to 33% (about 400 messages/day, S) | −$76 | $1,147 |

The cost moves most with **retrieved context size and volume**. Cap retrieved chunks and the output length (Day 4 spend guardrails).

## 8. Click steps: produce the real Pricing Calculator estimates (Solution Architect)

1. Open **https://calculator.aws/** → **Create estimate**.
2. **Choose region**: the team's approved sandbox region (`us-east-1` in [backend/.env.example](../../backend/.env.example)).
3. Search **Amazon Bedrock** → **Configure**. Choose the **model provider and model** (one small, one large) → pricing **On-Demand**. Enter **input and output tokens per month** from §3/§4 → **Save and add service**.
4. Add **Amazon OpenSearch Serverless** (or **Amazon S3** for S3 Vectors) for the vector store: minimum OCUs for a dev collection → **Save and add service**.
5. Option B only: add **AWS Step Functions** → Standard workflows → 26,400 executions × 10 transitions.
6. Add **Amazon CloudWatch** → logs ingested (estimate 2 GB/month).
7. Name the group "SDC Option A" (or B) → **Save and share** → copy the link into §3/§4 above.
8. Replace every **P** line in §1 with the calculator figure and its date. Rerun §6 and §7.

## 9. Open (not yet measured)
| Item | Owner | Due |
|------|-------|-----|
| Real token counts from three sample breaks (Converse `usage`) | AI Builder (M1 covering) | After the first Converse call ([runbook](../07-runbook/01-environments-and-sandbox.md)) |
| Real Bedrock model prices and vector-store floor from the calculator | Solution Architect | Sprint 2, Day 7 |
| Budget alarm and tag plan in the sandbox | Platform and DevOps | Sprint 2, Day 7 |
| Add cost per break to the criteria sheet with a target | Trust and Eval | Done: SC7, SC8 in [05-success-criteria.md](../01-discovery/05-success-criteria.md) |
