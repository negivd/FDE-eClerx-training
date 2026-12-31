# 03 · Options

Compare the solution options and recommend one. Not every break type needs an agent: "when we would choose differently" is part of the answer.

**Sprint 1 (Days 4–5)** · **Owner:** Solution Architect · **Contributors:** AI Builder (feasibility spike) · **Reviewer:** a different role

## The three options to compare

| Option | What it is | What to test |
|--------|-----------|--------------|
| A. Knowledge-base copilot | Bedrock Knowledge Base Q&A for analysts. Assistive, takes no actions. | Cheapest and safest. Does it move the success criteria enough? |
| B. Deterministic workflow | **Bedrock Flows**: prompt nodes for classification and drafting, a Knowledge Base node for the SOP answer, Lambda nodes for look-ups, approval and the outbox | Predictable and auditable. How well does it handle messy breaks? |
| C. Agent with approval gate | **Bedrock Agent**: action groups (trade, SSI, outbox) plus the Knowledge Base. The model chooses the steps; a human approves each action (return of control) | Most flexible. Cost, control and security burden. |

Build target per option: A uses **Amazon Bedrock Knowledge Bases**, B uses **Amazon Bedrock Flows**, C uses **Amazon Bedrock Agents**. The [spectrum scan](01-solution-spectrum-scan.md), [trade-off matrix](03-options-tradeoff-matrix.md) and [ADR-001](../04-architecture/ADR-001-solution-option.md) still name Step Functions and LangGraph on AgentCore, and have not been re-baselined yet (see §9 of the cost model below).

## Token cost model (tokens only)

| Field | Value |
|-------|-------|
| Scope | **Model tokens only**: input, output, cache read, cache write, reasoning (extended thinking) and embeddings. Vector store, Flows node charges, Lambda and logs are excluded (§9) |
| Version | v1.0, 2026-12-31 |
| Prepared by | M1 Vishwadeep Negi, on behalf of the Solution Architect |
| Inputs | [Token and cost model v1.1](../02-value/03-token-and-cost-model.md) (prices, measured tokens) · [spectrum scan §2](01-solution-spectrum-scan.md#2-six-break-types-on-the-spectrum) (break-type shares) · [data pack](../../data/README.md) (corpus size) · Day 4 deck (method, caching, batch) |

Markers: **L** list price · **M** measured · **S** said · **A** assumed. Every figure below follows from §2 and the formula in §1, so a reader can rerun it.

### 1. Formula

Cost of a call = **uncached input** × input price + **cache read** × read price + **cache write** × write price + (**output** + **reasoning**) × output price.

- **Reasoning tokens** (extended thinking) are billed as **output** tokens, and count against `maxTokens`.
- **Cache read** tokens are about 10% of the input price. **Cache write** tokens are 125% of it. A cached prefix pays a write when the cache is cold, then reads on every hit.
- Monthly cost = per-call cost × calls per break × share of breaks × 26,400.

### 2. Shared assumptions

| ID | Input | Value | Marker / source |
|----|-------|-------|-----------------|
| T1 | Volume | 1,200 breaks/day × 22 days = **26,400 breaks/month** | S (brief baseline; cost model C1) |
| T2 | Small model: Claude Haiku 4.5 (`us.*` profile) | per 1M tokens: **$1.10 in · $5.50 out · $0.11 cache read · $1.375 cache write** | L (cost model C2, us-east-1, 2026-11-01) |
| T3 | Large model: Claude Sonnet 4.5 (`us.*` profile) | per 1M tokens: **$3.30 in · $16.50 out · $0.33 cache read · $4.125 cache write** | L (cost model C3) |
| T4 | Embedding model for the KB: Titan Text Embeddings V2 | **$0.02** per 1M tokens | A: verify in the Price List API |
| T5 | Reasoning (extended thinking) | Billed at the model's output price. Minimum budget 1,024 tokens; the **average used** is assumed below each budget | A (Bedrock / Anthropic docs) |
| T6 | Cache hit rate where caching is used | **95%** | A: about 2 calls/min over the working day keeps the 5-minute cache TTL warm. 80% is tested in §8 |
| T7 | Minimum cacheable prefix | Sonnet 4.5: 1,024 tokens. Haiku 4.5: higher, so **classify is not cached** | A: check the current Bedrock prompt-caching docs |
| T8 | KB chunking and retrieval | Fixed-size chunks of **300 tokens**, 20% overlap. Top-k per option below | A (KB default chunking) |
| T9 | FX rate | ₹85 per US$ | A (cost model C13) |

### 3. Synthetic data: what it means for tokens

| Item (from the [data pack](../../data/README.md)) | Size | Token effect |
|---------------------------------------------------|------|--------------|
| 40 SOPs + 10 policy extracts (the KB corpus) | Assumed **about 2,500 tokens per document**. The 3 sample SOPs are only about 640 tokens in total (M, 2,544 characters ÷ 4), so the real pack is assumed to be longer | 50 × 2,500 × 1.2 overlap ≈ **150k tokens to embed** → **$0.003 per full sync**; under **$0.01/month** with a weekly re-sync |
| 300 historical tickets, 120 emails | Used for the golden set and evals, **not** indexed in the KB | Eval runs are a batch candidate (50% price), outside the monthly run cost |
| 5,000 trades, 150 SSI records | Read by Lambda / action-group look-ups | **0 model tokens.** Only the masked fields for one break enter a prompt (about 500 tokens, M: 463–604 in on the sample) |

**Reading.** Ingestion is negligible. **Per-query context dominates** (retrieved chunks, templates, agent history), so that is what the options below price.

### 4. Option A: Bedrock Knowledge Base (`RetrieveAndGenerate`, Sonnet 4.5)

Analysts ask; the KB retrieves and the model answers with citations. Assumed: **3 questions for 80% of breaks = 63,360 questions/month** (Day 4 demo assumption, A).

| Token component per question | Tokens | Source |
|------------------------------|--------|--------|
| KB generation prompt template + instructions | 500 | A |
| Retrieved chunks: top-k 8 × 300 | 2,400 | A (T8) |
| Session history (follow-up questions in the same session) | 500 | A (average over questions 1–3) |
| Analyst question | 100 | A |
| **Input** | **3,500** | Same as cost model C4 |
| **Output** (answer + citations) | **300** | A |
| **Reasoning** | **0** | SOP Q&A does not need extended thinking |
| Query embedding | 50 | A |
| **Cache** | **None in the base case** | `RetrieveAndGenerate` exposes no cache point |

| Monthly line | Tokens | Cost |
|--------------|--------|------|
| Input, uncached | 221.8M | $732 |
| Output | 19.0M | $314 |
| Query embeddings | 3.2M | < $1 |
| **A total (base)** | | **≈ $1,046/month** |
| *Optimised:* call `Retrieve` and then Converse with a **1,100-token cached prefix** (instructions, answer format, four-eyes reminder): 152.1M uncached in ($502) + 66.2M cache read ($22) + 3.5M cache write ($14) + output ($314) | | ***≈ $852/month*** |

### 5. Option B: Bedrock Flows

A fixed flow: **Input → classify (prompt node) → look-ups (Lambda) → SOP answer (KB node) → condition → draft (prompt node, 60%) → approval and outbox (Lambda) → Output.** Only the prompt and KB nodes use tokens.

| Node | Model | In | Out | Reasoning | Cached prefix | Share | Source |
|------|-------|----|-----|-----------|---------------|-------|--------|
| Classify (prompt node) | Haiku 4.5 | 1,000 | 200 | 0 | None (below the Haiku minimum, T7) | 100% | **M + A** (cost model C5: measured 504 / 198 mean, + 500 for label examples) |
| Trade / SSI look-up (Lambda) | n/a | 0 | 0 | 0 | n/a | 100% | Deterministic |
| SOP answer (KB node, retrieve and generate) | Sonnet 4.5 | 4,000 | 400 | **800 average** (1,024 budget) | None (KB node template) | 100%; **reasoning on 26%** | A: C6 (instructions 500 + break 500 + top-k 10 × 300). Reasoning only for **price/quantity (17%) and corporate actions (9%)**, where tolerance or entitlement must be reasoned out. Route with the condition node |
| Draft (prompt node) | Sonnet 4.5 | 1,800 | 300 | 0 | 1,200 (system + 5-line format + example) in the optimised case | 60% | In: A; out: **M** (245–300) (cost model C7) |
| Approval and outbox (Lambda) | n/a | 0 | 0 | 0 | n/a | 100% | The human approves; no tokens |

| Monthly line | Tokens | Cost |
|--------------|--------|------|
| Classify: 26.4M in, 5.3M out | 31.7M | $58 |
| SOP answer: 105.6M in, 10.6M out | 116.2M | $523 |
| Reasoning on the SOP answer (6,864 breaks × 800) | 5.5M | $91 |
| Draft: 28.5M in, 4.8M out | 33.3M | $172 |
| Query embeddings | 2.6M | < $1 |
| **B total (base)** | | **≈ $844/month** |
| *Without reasoning* | | *≈ $753/month* (matches cost model §4 tokens) |
| *Optimised:* classify `maxTokens` capped at 80 (enum `next_step`): −$17. Draft 1,200-token prefix cached: 9.5M uncached ($31) + 18.1M read ($6) + 1.0M write ($4): −$53 | | ***≈ $774/month*** |

### 6. Option C: Bedrock Agent (Sonnet 4.5 orchestration)

A Bedrock Agent runs a **ReAct-style orchestration loop**. Every orchestration call re-sends the **orchestration prompt template, the agent instructions, the action-group schemas and the KB description**, plus the growing trace of earlier steps. This fixed overhead is what makes C expensive. Pre-processing and post-processing prompts are **off** (A). Approval uses **return of control**, so the analyst's approval is a pause, not an extra model call.

| Token component | Tokens | Source |
|-----------------|--------|--------|
| Static block per orchestration call (default template ≈ 1,800 + instructions ≈ 700 + 4 action-group / KB schemas ≈ 1,000) | **3,500** | A: confirm with the agent trace (`modelInvocationInput`) |
| Break details (masked) | 500 | M (463–604 on the sample) |
| History: each earlier step adds its rationale, tool call and tool result | **+550 per step** | A |
| Orchestration calls per break: plan/classify → trade look-up → SSI look-up → SOP (KB) → propose and draft | **5 average** (step budget 12, `SDC_MAX_AGENT_STEPS`) | A |
| Output per call (rationale + tool-call JSON); final call writes the draft | 250; **400** on the last call | A; draft from C7 (M) |
| **Reasoning** (extended thinking in orchestration) | **500 average per call** (1,024 budget) | A: tool choice on untrusted email is where reasoning earns its cost |
| KB response-generation call (the agent's KB template) | 3,500 in / 300 out, once per break | A (as Option A) |

**Input per orchestration call grows each step:**

| Call | 1 | 2 | 3 | 4 | 5 | **Per break** |
|------|---|---|---|---|---|---------------|
| Input tokens | 4,000 | 4,550 | 5,100 | 5,650 | 6,200 | **25,500** |
| Output + reasoning | 250 + 500 | 250 + 500 | 250 + 500 | 250 + 500 | 400 + 500 | **1,400 + 2,500** |

| Monthly line | Tokens | Cost |
|--------------|--------|------|
| Orchestration input, uncached | 673.2M | $2,222 |
| Orchestration output | 37.0M | $610 |
| Orchestration reasoning | 66.0M | $1,089 |
| KB response generation: 92.4M in, 7.9M out | 100.3M | $436 |
| Query embeddings | 2.6M | < $1 |
| **C total (base)** | | **≈ $4,356/month** |
| *Without reasoning* | | *≈ $3,267/month* |
| *Optimised:* cache the 3,500-token static block on every orchestration call: 211.2M uncached ($697) + 438.9M read ($145) + 23.1M write ($95) | | ***≈ $3,072/month*** (≈ $1,983 also without reasoning) |

### 7. Compare

| Monthly token cost | A · Knowledge Base | B · Flows | C · Agent |
|--------------------|-------------------:|----------:|----------:|
| Input, uncached | $732 | $472 | $2,527 |
| Cache read + write | $0 base · $36 optimised | $0 base · $10 optimised | $0 base · $240 optimised |
| Output | $314 | $282 | $740 |
| Reasoning | $0 | $91 | $1,089 |
| Embeddings | < $1 | < $1 | < $1 |
| **Total, base** | **$1,046** | **$844** | **$4,356** |
| Total, without reasoning | $1,046 | $753 | $3,267 |
| **Total, optimised** (caching + output caps, reasoning kept) | **$852** | **$774** | **$3,072** |
| Per year, base | ≈ $12,500 (₹10.7 lakh) | ≈ $10,100 (₹8.6 lakh) | ≈ $52,300 (₹44.4 lakh) |
| **Token cost per break, base** | $0.040 (**₹3.4**) | $0.032 (**₹2.7**) | $0.165 (**₹14.0**) |
| Token cost per break, optimised | $0.032 (₹2.7) | $0.029 (₹2.5) | $0.116 (₹9.9) |
| Within SC8 (≤ ₹5 per break)? | ✅ | ✅ | ❌ (₹6.4 at best, cached and without reasoning) |
| Model calls per break | 2.4 (questions) | 2.6 | 6 |

**Reading.**
- **B is the cheapest in tokens.** It makes one grounded answer call per break and pays for reasoning only on the 26% of breaks that need it.
- **A pays the large model for every analyst question.** It drafts nothing, so its per-break cost buys less.
- **C costs about 5× B.** That isn't one expensive call: the managed agent re-sends about 3,500 tokens of template and schemas on each of its 5 steps, and history accumulates. Caching that static block is the single biggest saving in the model (−$1,284/month). Even so, C cannot meet SC8 unless reasoning is also limited.
- At every option, token cost per break (₹2.5–14) is small next to ₹264 of analyst time per break, so it does not change the recommendation. It does show that **C should be scoped to corporate actions only** (9%, about $390/month base at that share) if it is ever needed ([matrix §5](03-options-tradeoff-matrix.md#5-when-we-would-choose-differently)).

### 8. Sensitivity and least certain inputs

| Change (one at a time) | Option | Effect / month |
|------------------------|--------|----------------|
| KB top-k 8 → 5 chunks | A | −$188 |
| KB top-k 8 → 12 chunks | A | +$251 |
| Retrieved SOP text in the answer step 4,000 → 7,000 | B | +$261 |
| Reasoning on **every** break, not 26% | B | +$258 |
| Reasoning average 800 → 2,000 tokens | B | +$136 |
| Agent averages **8** orchestration steps, not 5 | C | **+$2,888** (+$833 if the static block is cached) |
| Reasoning average 500 → 1,000 per agent call | C | +$1,089 |
| Cache hit rate 95% → 80% | A optimised / C optimised | +$40 / +$263 |
| Volume doubles (2,400 breaks/day) | All | Token cost doubles (linear) |
| 30% of calls moved to batch inference (50% price) | Evals and nightly re-scoring only | Not live handling; applies outside this run cost |

**Least certain, and how we close them:**
1. **Agent step count and static block size (C).** Read the real values from the Bedrock Agent trace on the 8 sample breaks in Sprint 2.
2. **Prompt-caching support.** Check whether caching is available in Flows prompt nodes and in Bedrock Agents for Sonnet 4.5 in us-east-1, and confirm the Haiku 4.5 minimum prefix. If caching isn't supported, use the base figures.
3. **Retrieved context on the full 40-SOP pack (A, B).** Measure once the KB is built (2.3), as in [cost model §7a](../02-value/03-token-and-cost-model.md#7a-the-three-least-certain-inputs-try-it-3-step-6).

### 9. Excluded, and how this differs from earlier figures

**Excluded** (tokens only, as asked): OpenSearch Serverless or S3 Vectors for the KB, Bedrock Flows node-transition charges, Lambda, CloudWatch and contingency. Those fixed lines are in [cost model §1 C9–C12](../02-value/03-token-and-cost-model.md#1-assumptions) and add about $370–670/month, depending on the option.

**Differences from the [token and cost model v1.1](../02-value/03-token-and-cost-model.md) and the [trade-off matrix](03-options-tradeoff-matrix.md):**

| Option | Earlier token cost / month | This model (base) | Why |
|--------|---------------------------|-------------------|-----|
| A | $1,045 | $1,046 | Same token assumptions; embeddings added |
| B | $753 | $844 | Reasoning added on 26% of SOP answers (+$91) |
| C | $1,712 (LangGraph on AgentCore, rough) | $4,356 | Bedrock Agents' managed orchestration template and schemas are re-sent on every step (3,500 tokens), history accumulates, and reasoning is added. The earlier figure assumed 4 lean 3,000-token calls |

The trade-off matrix cost row and ADR-001 still use the earlier figures. Re-baselining them is a follow-up for the Solution Architect. The new C figure **strengthens** the matrix's conclusion: B is preferred, and C is only for corporate actions.

## Documents expected

| File | Increment | Contents |
|------|-----------|----------|
| `01-solution-spectrum-scan.md` | Sprint 1 | Rule, RPA, workflow, RAG and agent mapped against the six break types |
| `02-feasibility-spike.md` | Sprint 1 | Bedrock playground and Converse API experiments on sample breaks: what worked and what didn't |
| `03-options-tradeoff-matrix.md` | 1.8 | The three options scored on fit, cost, feasibility, adoption and security. A preferred option, plus "when we would choose differently". |

The recommendation is recorded as `ADR-001-solution-option.md` in [04-architecture](../04-architecture/).

## Done when (Sprint 1 exit gate)
- The options matrix with cost and value rationale is complete, and a preferred option is recommended.
- ✅ A token cost model for A (Knowledge Base), B (Flows) and C (Agent) is in place above, covering input, output, cache and reasoning tokens. Calculator links and fixed lines are tracked in the [cost model](../02-value/03-token-and-cost-model.md).
