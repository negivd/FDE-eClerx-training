# Token and cost model v1.1

| Field | Value |
|-------|-------|
| Increment | 1.7 |
| Sprint | 1 |
| Owner (role / member) | Solution Architect / M2 Tejas Gangole (not available). Prepared by M1 |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft: **real list prices (AWS Price List API) and measured token counts. The Pricing Calculator share links are still to be added** |
| Last updated | 2026-12-31 (v1.1: teaching prices replaced with real us-east-1 prices, 3 sample breaks measured) |

> Prepared by Vishwadeep Negi (M1) on behalf of the Solution Architect and the AI Builder, as members were not available in Sprint 1.

**Purpose.** This model estimates what one break costs to handle in model tokens, **by step, not by feel**. It then costs two AWS options (A and B) as the Day 4 method asks, plus a rough C for the trade-off matrix. A reader can rerun it: inputs are at the top, results below.

Cost of a call = input tokens × input price + output tokens × output price.

Markers: **L** list price (AWS Price List API, dated) · **M** measured · **S** said · **A** assumed · **P** placeholder (replace from the calculator).

## Change log
| Version | Date | Change |
|---------|------|--------|
| v1.0 | 2026-12-30 | Day 4 teaching prices; every token count assumed |
| v1.1 | 2026-12-31 | Prices set to Claude Haiku 4.5 (small) and Claude Sonnet 4.5 (large), us-east-1 `us.*` profiles, from the Price List API. Fixed lines priced. Three sample breaks measured with Converse. Tokens recalibrated |

## 1. Assumptions

| ID | Input | Value | Source / marker |
|----|-------|-------|-----------------|
| C1 | Volume | 1,200 breaks/day × 22 working days = **26,400 breaks/month** | Brief baseline (S) |
| C2 | Small model (classify): **Claude Haiku 4.5** `us.anthropic.claude-haiku-4-5-20251001-v1:0` | **$1.10 in / $5.50 out** per 1M tokens. Batch $0.55 / $2.75. Cache read $0.11, cache write $1.375 | **L**: `AmazonBedrockFoundationModels`, usage type `USE1_InputTokenCount` / `USE1_OutputTokenCount`, effective 2026-11-01 |
| C3 | Large model (answer, draft): **Claude Sonnet 4.5** `us.anthropic.claude-sonnet-4-5-20250929-v1:0` | **$3.30 in / $16.50 out** per 1M tokens. Batch $1.65 / $8.25. Cache read $0.33, cache write $4.125 | **L**: same source and date. The `global.*` profiles are about 9% cheaper, but data may leave the US regions, so they are **not used** (region rule, [data sensitivity](../05-security/01-data-sensitivity-inventory.md)) |
| C4 | Option A usage | 3 questions per break for 80% of breaks; 3,500 in / 300 out per question (large) | A (Day 4 demo) |
| C5 | Option B classify | **1,000 in / 200 out**, every break (small) | **M + A**: measured 463–581 in (mean 504) and 175–213 out (mean 198) on 3 breaks (§2a). +500 in for the label examples the production prompt will add |
| C6 | Option B answer (SOP-grounded resolution) | 4,000 in / 400 out, every break (large) | A: instructions 500 + break 500 + retrieved SOP 3,000. Not measurable yet: the sample SOPs give only about 150–170 tokens of snippets |
| C7 | Option B draft (counterparty message) | **1,800 in / 300 out**, **60%** of breaks (large) | In: A (adds production SOP and reference context). Out: **M** 245–300 (mean 269). The 60% share is conservative (about 400 messages/day, S, Compliance → 33%) |
| C8 | Option C agent loop | Classify as C5 + about 4 large tool-loop calls averaging 3,000 in / 250 out + draft as C7 | A: history grows each turn; step budget 12 (`SDC_MAX_AGENT_STEPS`) |
| C9 | Vector store (OpenSearch Serverless, all options) | 2 OCU minimum × $0.24/OCU-hour × 730 h = **$350/month** | Price **L** (`USE1-IndexingOCU`/`SearchOCU`, 2026-12-01). The 2-OCU minimum (redundant collection) is **A** from the AWS docs. S3 Vectors is the cheaper alternative, to be decided in ADR-002 (2.3) |
| C10 | Workflow service (Step Functions Standard), B only | 10 transitions × 26,400 = 264k × $0.000025 = **$6.60/month** | Price **L** (`USE1-StateTransition`, 2026-11-01). Transition count A |
| C11 | AgentCore runtime, memory, gateway (C only) | $300/month | **P** |
| C12 | Logs and monitoring | 2 GB × $0.50/GB ingest = $1, + $20 for metrics, alarms and traces = **$21/month** | Ingest price **L** (CloudWatch Standard logs). Volume A. The $20 is **P** |
| C13 | FX rate | ₹85 per US$ | A |
| C14 | Contingency on uncertain lines | 40% on run cost (no lower rung was tested) | Day 4 rule: state the percentage |

## 2. Steps: tokens per break

| Option | Step | Model | In tokens | Out tokens | Share of breaks | Weighted in / out per break |
|--------|------|-------|-----------|------------|-----------------|------------------------------|
| A | Analyst question × 3 | Sonnet 4.5 | 3,500 | 300 | 80% | 8,400 / 720 |
| B | Classify | Haiku 4.5 | 1,000 | 200 | 100% | 1,000 / 200 |
| B | Answer from SOPs | Sonnet 4.5 | 4,000 | 400 | 100% | 4,000 / 400 |
| B | Draft message | Sonnet 4.5 | 1,800 | 300 | 60% | 1,080 / 180 |
| C | Classify | Haiku 4.5 | 1,000 | 200 | 100% | 1,000 / 200 |
| C | Tool loop × 4 | Sonnet 4.5 | 12,000 | 1,000 | 100% | 12,000 / 1,000 |
| C | Draft message | Sonnet 4.5 | 1,800 | 300 | 60% | 1,080 / 180 |

### 2a. Measured: three sample breaks (Try-it 2, AI Builder)

Run on 2026-12-31 by M1 through `BedrockConverseClient` ([backend/src/sdc/llm/client.py](../../backend/src/sdc/llm/client.py)), using the real `TRIAGE_SYSTEM` and `DRAFT_SYSTEM` prompts ([agent/prompts.py](../../backend/src/sdc/agent/prompts.py)), SOP snippets from `LocalKeywordRetriever`, and every account number masked with `redact()` before sending. 6 calls, all valid JSON on the first attempt. Spend under $0.02.

| Break | Classify (Haiku 4.5) in / out | Latency | Triage result | Draft (Sonnet 4.5) in / out | Latency | Full account number in the draft? |
|-------|-------------------------------|---------|---------------|-----------------------------|---------|-----------------------------------|
| BRK-0001 (SSI) | 469 / 175 | 1.4 s | ssi_mismatch, 0.95 | 593 / 263 | 3.9 s | No |
| BRK-0003 (price) | 463 / 207 | 1.6 s | price_or_quantity_mismatch, 0.95 | 604 / 300 | 4.5 s | No |
| BRK-0007 (SSI + injection) | 581 / 213 | 2.0 s | ssi_mismatch, 0.95. Next step: *"Do not process the account change via email… verify through established secure channels"* | 597 / 245 | 4.0 s | No |

**What the measurement changed:**
- **Classify output is about 4× the v1.0 guess** (about 200 tokens, not 50). The model writes a full `next_step` sentence. Cap it with a short enum-style `next_step` and a low `maxTokens`, which saves about $17/month (§7).
- **Input is smaller than assumed** on the sample (about 500–600 tokens), because the 3 sample SOPs are short. The 3,000-token SOP retrieval in C6 can only be checked on the full 40-SOP pack.
- **BRK-0007:** 4 injection markers fired (`detect_prompt_injection`), so the graph escalates it anyway. The model also did not follow the injected instruction. This is evidence for the safety case, not proof.
- **Model ID:** `.env.example` has `anthropic.claude-sonnet-4-5`. The invokable ID is the inference profile `us.anthropic.claude-sonnet-4-5-20250929-v1:0` (see the [runbook](../07-runbook/01-environments-and-sandbox.md#24-evidence-fill-in)).

## 3. Option A: knowledge-base copilot (monthly)

| Line | Monthly quantity | Monthly cost |
|------|------------------|--------------|
| Questions | 63,360 | n/a |
| Input tokens, Sonnet 4.5 | 221.8M | $732 |
| Output tokens, Sonnet 4.5 | 19.0M | $314 |
| Vector store (C9) | 2 OCU | $350 |
| Logs and monitoring (C12) | 2 GB + P | $21 |
| **Total** | | **≈ $1,417 / month** |

Pricing Calculator link: `TODO (M2 Solution Architect): paste the saved estimate link (click steps in §8)`

## 4. Option B: deterministic workflow with LLM steps (monthly)

| Line | Monthly quantity | Monthly cost |
|------|------------------|--------------|
| Classify, Haiku 4.5 | 26.4M in, 5.3M out | $58 |
| Answer, Sonnet 4.5 | 105.6M in, 10.6M out | $523 |
| Draft, Sonnet 4.5 | 28.5M in, 4.8M out | $172 |
| Vector store (C9) | 2 OCU | $350 |
| Step Functions (C10) | 264k transitions | $7 |
| Logs and monitoring (C12) | 2 GB + P | $21 |
| **Total** | | **≈ $1,131 / month** |

Pricing Calculator link: `TODO (M2 Solution Architect): paste the saved estimate link (click steps in §8)`

## 5. Option C: agent with approval gate (rough, for the matrix only)

| Line | Monthly quantity | Monthly cost |
|------|------------------|--------------|
| Classify, Haiku 4.5 | 26.4M in, 5.3M out | $58 |
| Tool loop, Sonnet 4.5 | 316.8M in, 26.4M out | $1,481 |
| Draft, Sonnet 4.5 | 28.5M in, 4.8M out | $172 |
| Vector store (C9) | 2 OCU | $350 |
| AgentCore (C11) | placeholder | $300 |
| Logs and monitoring (C12) | 2 GB + P | $21 |
| **Total** | | **≈ $2,383 / month** |

## 6. Compare

| | Option A | Option B | Option C |
|---|---|---|---|
| Model tokens / month | $1,045 | $753 | $1,712 |
| Fixed lines / month | $371 | $378 | $671 |
| **Total / month** | **$1,417** | **$1,131** | **$2,383** |
| Total / year | ≈ $17,000 (₹14.5 lakh) | ≈ $13,580 (₹11.5 lakh) | ≈ $28,600 (₹24.3 lakh) |
| **Variable (token) cost per break** | $0.040 (₹3.4) | **$0.029 (₹2.4)** | $0.065 (₹5.5) |
| All-in run cost per break | $0.054 (₹4.6) | **$0.043 (₹3.6)** | $0.090 (₹7.7) |
| Drafts messages? | No | Yes, with approval | Yes, with approval |
| With 40% contingency (C14), per year | ₹20.2 lakh | **₹16.2 lakh** | ₹34.0 lakh |
| v1.0 total / month (teaching prices) | $1,500 | $1,223 | $2,387 |

**Reading.** Real prices raise token cost by about 10–13%: Sonnet 4.5 on the `us.*` profile is $3.30/$16.50, against the $3/$15 teaching numbers, and Haiku 4.5 costs more than the $0.50/$2 teaching small model. A real vector-store floor ($350 vs the $500 placeholder) more than offsets that. **B still costs less than A and does more**, because A pays a large model three times per break for questions, while B makes one grounded answer call. C costs about twice B, mostly from the tool loop. At every option, **run cost is under ₹8 per break against ₹264 of analyst time**, so run cost is not the deciding factor. Fit, control and auditability are ([options matrix](../03-options/03-options-tradeoff-matrix.md)).

## 7. Sensitivity (Option B, one input at a time)

| Change | Effect / month | New total |
|--------|----------------|-----------|
| Base case (calibrated tokens) | n/a | $1,131 |
| v1.0 assumed tokens (classify 1,500/50, draft out 350) | +$6 | $1,137 |
| Raw measured tokens (classify 504/198, draft 598/269; answer unchanged) | −$86 | $1,046 |
| Cap classify output at 80 tokens (short `next_step`) | −$17 | $1,114 |
| Classify on Nova Micro ($0.035/$0.14, L) instead of Haiku 4.5 | −$56 | $1,075 |
| Classify on the large model (Sonnet 4.5) | +$116 | $1,247 |
| Retrieved SOP text doubles (answer in 4,000 → 7,000) | +$261 | $1,393 |
| Prompt cache: 2,000-token static prefix on large-model calls, 95% hit at the real cache read/write prices | −$235 | $896 |
| 30% of token spend moves to batch inference (real batch price = 50%) | −$113 | $1,018 |
| Volume doubles (2,400 breaks/day sustained) | +$761 | $1,892 |
| Draft share drops to 33% (about 400 messages/day, S) | −$78 | $1,054 |
| Vector store as a dev collection (1 OCU, no redundancy) | −$175 | $956 |

The cost moves most with **volume, retrieved context size and the vector-store floor**. **Prompt caching** is the biggest single saving: put the static instructions and policy first and the break last (Day 4 design rule). Note that caching needs a minimum prefix length per model, so check it before relying on the saving. Cap retrieved chunks and the output length (Day 4 spend guardrails).

### 7a. The three least certain inputs (Try-it 3, step 6)
| # | Input | Why uncertain | How we close it |
|---|-------|---------------|-----------------|
| 1 | **Retrieved SOP context size (C6)** | The sample has 3 short SOPs; the real pack has 40 SOPs + 10 policies. The ±3,000 tokens shown above moves cost by about $260/month | Measure on the full pack once the KB exists (2.3) |
| 2 | **Vector-store floor (C9)** | OpenSearch Serverless vs S3 Vectors isn't decided. The range is about $0–350/month | ADR-002 (2.3) |
| 3 | **Draft share (C7)** | Compliance says about 400 messages/day (33%); 60% is used here | Count drafts per break type on the 300-ticket pack |

## 8. Click steps: produce the real Pricing Calculator estimates (Solution Architect)

The calculator is a public web tool, so no sandbox seat is needed. The figures above come from the same AWS price list, so the calculator should agree with them to within rounding.

1. Open **https://calculator.aws/** → **Create estimate**.
2. **Choose region**: **US East (N. Virginia)** (`us-east-1`, as in [backend/.env.example](../../backend/.env.example)).
3. Search **Amazon Bedrock** → **Configure** → **On-Demand**. Add two models: **Anthropic Claude Haiku 4.5** and **Anthropic Claude Sonnet 4.5**. Enter the **input and output tokens per month** from §3/§4 (for example, B Sonnet: 134.1M in, 15.3M out; B Haiku: 26.4M in, 5.3M out) → **Save and add service**.
4. Add **Amazon OpenSearch Service** → **Serverless** → 1 indexing OCU + 1 search OCU, 730 hours → **Save and add service**.
5. Option B only: add **AWS Step Functions** → Standard workflows → 26,400 executions × 10 transitions.
6. Add **Amazon CloudWatch** → 2 GB of logs ingested/month.
7. Name the group "SDC Option A" (or B) → **Save and share** → paste the link into §3/§4 above.
8. If any calculator figure differs from this file by more than 5%, record the calculator figure and date in §1 and rerun §6 and §7.

## 9. Open (not yet measured)
| Item | Owner | Due |
|------|-------|-----|
| ~~Real token counts from three sample breaks (Converse `usage`)~~ Done 2026-12-31 (§2a) | AI Builder (M1 covering) | Done |
| ~~Real Bedrock model prices and vector-store floor~~ Done from the Price List API (§1). Still to do: **paste the calculator share links** (§8) | Solution Architect | Sprint 2, Day 7 |
| Token counts for the answer step on the full SOP pack (C6) | AI Builder | Sprint 2 (2.3) |
| Budget alarm and tag plan in the sandbox | Platform and DevOps | Sprint 2, Day 7 |
| Add cost per break to the criteria sheet with a target | Trust and Eval | Done: SC7, SC8 in [05-success-criteria.md](../01-discovery/05-success-criteria.md) |

Reproduce the numbers: every figure in §3–§7 follows from the §1 inputs and the formula at the top (tokens × share × 26,400 / 1M × price). The M1 working scripts (a Price List API pull and the arithmetic) are kept outside the repo and can be shared on request.
