# Options trade-off matrix v1

| Field | Value |
|-------|-------|
| Increment | 1.8 |
| Sprint | 1 |
| Owner (role / member) | Solution Architect / M2 Tejas Gangole (not available). Prepared by M1 |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft: recommendation for the Day 6 readout |
| Last updated | 2026-12-31 (cost and value rows from cost model v1.1 / ROI v1.2) |

> Prepared by Vishwadeep Negi (M1) on behalf of the Solution Architect, as members were not available in Sprint 1.

**Inputs:** [spectrum scan](01-solution-spectrum-scan.md) · [pain-point log](../01-discovery/04-pain-point-log.md) · [success criteria](../01-discovery/05-success-criteria.md) · [token and cost model v1.1](../02-value/03-token-and-cost-model.md) · [ROI model v1.2](../02-value/02-roi-model-v1.md) · [Day 4 Try-it log](04-day4-try-it-log.md) · [feasibility spike](02-feasibility-spike.md).

## 1. The options

| Option | What it is | Takes actions? |
|--------|-----------|----------------|
| **A. Knowledge-base copilot** | Bedrock Knowledge Base Q&A over the SOPs, with citations. Analysts ask; it answers | No. Assistive only, drafts nothing |
| **B. Deterministic workflow** | Fixed steps (classify → look up → retrieve SOP → propose/draft → **approve** → batch line/send → log). LLM steps for classification, explanation and drafting. Step Functions or Bedrock Flows, or a fixed-edge graph | Drafts and prepares writes; **an analyst approves each one** |
| **C. Agent with approval gate** | LangGraph agent on AgentCore that chooses tools and steps; a human approves each action | Yes, with approval |

## 2. Scores (1 = poor, 5 = strong)

| Criterion | Weight | A | B | C | Rationale |
|-----------|--------|---|---|---|-----------|
| **Fit** to the pilot slice and success criteria | 30% | 2 | 4 | 4 | A removes the SOP search (about 5 of 20 min) but not look-ups or drafting, so SC1 ≤ 15 min is unlikely. B covers the fixed SSI/allocation path end to end. C fits too, but its flexibility isn't needed for 91% of volume |
| **Cost** (run + build) | 15% | 4 | 5 | 3 | Run cost/month (real list prices): A ≈ $1,417 · **B ≈ $1,131** · C ≈ $2,383. C needs more build and test effort |
| **Feasibility** in the program timeline | 20% | 5 | 4 | 3 | A is managed. B needs the batch-file builder and approval UI. C adds AgentCore deployment, tool permissions and a step budget |
| **Adoption** (Ops lead: "analysts keep control", "cites the SOP", "drafts I don't rewrite") | 15% | 4 | 4 | 3 | A is low risk but low value. B is predictable, so analysts learn it fast. C's varying paths are harder to trust and explain |
| **Security and control** (four-eyes, no autonomous writes, injection, audit) | 20% | 5 | 4 | 2 | A has no write path. B has a fixed path, so it is **auditable step by step**, and the injection surface is one parse step. C's tool loop on untrusted email is the highest excessive-agency and injection risk |
| **Weighted score** | 100% | **3.80** | **4.15** | **3.10** | |

Sensitivity on the weights: with security and control at 35% (InfoSec view; fit 25, cost 10, feasibility 15, adoption 15), A rises to 4.00 and B is 4.10, so they are close. With fit at 60%, B is 4.10, C 3.50 and A 3.00. **C never beats B under any weighting**, because it scores no higher than B on any criterion.

## 3. Cost and value rationale

| Item (annual, base case) | A | B | C |
|--------------------------|---|---|---|
| Effective handling-time saving | ≈ 10% (A: SOP step only) | 23% (ROI base) | ≈ 24% (A: + some corporate-action help) |
| Gross benefit (D1 + D2) | ≈ ₹1.06 crore (A) | ₹2.37 crore | ≈ ₹2.44 crore (A) |
| Run cost incl. 40% contingency + support | ≈ ₹0.32 crore | ₹0.29 crore | ≈ ₹0.43 crore |
| **Net annual benefit** | **≈ ₹0.75 crore** | **₹2.08 crore** | **≈ ₹2.0 crore** |
| One-off build (A14, adjusted) | ₹45 lakh (A) | ₹70 lakh | ₹95 lakh (A) |
| Payback | ≈ 7 months | **≈ 4 months** | ≈ 6 months |
| Run cost per break (all-in) | ₹4.6 | **₹3.6** | ₹7.7 |

Option B figures come from the [ROI model v1.2 §6](../02-value/02-roi-model-v1.md#6-options-cost-and-value-side-by-side-feeds-the-18-matrix). The A and C rows are scaled estimates (A) for comparison only.

## 4. Recommendation

**Preferred: Option B, a deterministic workflow with LLM steps and two human approval gates**, using a Bedrock Knowledge Base (A's component) for cited SOP retrieval.

- It fits how the work is actually done: the SSI and allocation path can be drawn in advance (Day 4: "if you can draw the steps in advance, a workflow beats an agent").
- It is the cheapest per break and has the fastest payback.
- Its fixed path is the easiest to audit for Compliance and to defend at the Sprint 3 governance panel. **Unapproved writes = 0** is checked by design.
- It answers the sponsor's "full automation" ask honestly: the routine work is automated and a person approves.

**Implementation note for Sprint 2.** The brief's Sprint 2 increments (2.6 LangGraph agent, 2.8 human-approval interrupt) are kept. We build the graph with **fixed edges** (intake → classify → extract → retrieve → lookup → propose → approve → act → log), using conditional edges only to escalate. That is Option B's behaviour, built with the program's toolchain. Step Functions orchestrates the end-of-day batch in Sprint 3.

## 5. When we would choose differently

| If… | Then choose | Why |
|-----|-------------|-----|
| The sponsor wants the **cheapest, safest first step**, or Compliance won't accept any write path in the pilot | **A** | No actions means the least governance; it still cuts SOP search time |
| Corporate actions (9%, about 70% escalated) become the priority, or the Sprint 2 trial shows that messy free-text breaks don't fit fixed steps | **C for that break type only**, behind the same approval gate | The path varies with the notice; tools plus reasoning are needed |
| The Sprint 2 golden set shows the classifier below the SC4 floor (85%) | Stay on B but move classification to a larger model, or add rules | The cost impact is small (+$116/month on real prices) |
| Volume or latency targets change sharply (e.g. sustained 1,600+/day) | B with batch inference for non-urgent steps | Cost moves most with volume and context size |

Decision recorded in [ADR-001](../04-architecture/ADR-001-solution-option.md).
