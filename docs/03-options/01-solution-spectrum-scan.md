# Solution spectrum scan

| Field | Value |
|-------|-------|
| Increment | Sprint 1 (Solution Architect; feeds 1.8) |
| Sprint | 1 |
| Owner (role / member) | Solution Architect / M2 Tejas Gangole (not available). Prepared by M1 |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft |
| Last updated | 2026-12-30 |

> Prepared by Vishwadeep Negi (M1) on behalf of the Solution Architect, as members were not available in Sprint 1.

**Rule (Day 4).** Move right only when the rung on the left cannot meet the success criteria. Each step right buys control, but costs effort, risk and run cost.

## 1. The five rungs, applied to Northbridge

| Rung | What it is | Fit for the SDC | Verdict |
|------|-----------|-----------------|---------|
| 1 · SaaS copilot | Bought and configured (vendor copilots, Q-style assistants) | Answers SOP questions fast, but **no custom four-eyes approval flow**, no batch-file integration, and data handling is whatever the product allows | ❌ Fails C1 (four-eyes), C2 (batch core) and C6 (region, SSI confidential) |
| 2 · Managed AWS (Bedrock Knowledge Bases, Bedrock Agents) | Managed retrieval with citations; managed agent with action groups | A KB is a good fit for **SOP retrieval with citations** (P2). On its own it takes no actions = **Option A** | ✅ A **component** in every option |
| 3 · Workflow (Step Functions, Bedrock Flows) | Fixed, auditable path; the LLM does one job per step | SSI, allocation, price/qty and unmatched confirmations follow **steps you can draw in advance** = **Option B** | ✅ **Best fit for the pilot slice** |
| 4 · Agent framework on AgentCore (LangGraph) | The model chooses the next step and calls tools in a loop | Only corporate actions (9%) have a varying path = **Option C** | ⚠️ Later, for corporate actions only |
| 5 · Custom build | Own services and code | Needed only for the **integration and controls**: batch-file builder for the legacy core, approval UI, audit trail | ✅ Build only these parts |

**Build vs buy (Day 4).** Buy the commodity parts (models, KB, vector store, workflow engine). **Build** the integration with the batch-only Settlement Core, the approval step and the audit trail, because no product covers "legacy batch file + four-eyes + SSI masking".

## 2. Six break types on the spectrum

| Break type | Share | Input | Path | Lowest rung | Reason |
|------------|-------|-------|------|-------------|--------|
| SSI mismatch | 28% | Fields + some email | Fixed | **3 Workflow** (LLM drafts, human approves) | Deterministic lookup; LLM only for the message |
| Missing or wrong allocation | 20% | Structured | Fixed | **3 Workflow** with a **rule** step | Allocation logic is deterministic. *Placed lower than we first thought: no LLM needed except for the chaser draft* |
| Price or quantity mismatch | 17% | Structured | Fixed | **3 Workflow** (rule + LLM explanation) | The tolerance comparison is a rule |
| Unmatched confirmation | 15% | Status | Fixed, timed | **3 Workflow** (timer + drafted chaser) | Repetitive follow-up |
| Corporate-action impact | 9% | Free-text notices | Varies | **2 KB / RAG** now; **4 Agent** a candidate later | Reading notices needs language skills; the human decides entitlement |
| Insufficient securities | 11% | Structured | Fixed alert | **Rule** inside the workflow | Funding decision is human |

**Least sure of:** corporate actions. If RAG-plus-analyst doesn't move SC2 (escalations), an agent may be justified in Sprint 2+.

## 3. Mapping to the three project options

| Option | Rung | What to test (brief) |
|--------|------|----------------------|
| A. Knowledge-base copilot | 2 Managed AWS | Does answer-only move the criteria enough? |
| B. Deterministic workflow | 3 Workflow (+2 KB, +5 integration) | Does it handle messy breaks well enough? |
| C. Agent with approval gate | 4 Agent on AgentCore (+2, +5) | Is the cost and control burden worth it? |

Scored in [03-options-tradeoff-matrix.md](03-options-tradeoff-matrix.md).
