# ROI model v1.2

| Field | Value |
|-------|-------|
| Increment | 1.6 (ROI part; process maps are in [01-process-maps.md](01-process-maps.md); the value narrative is in [04-value-narrative.md](04-value-narrative.md)) |
| Sprint | 1 |
| Owner (role / member) | Client Lead / M1 Vishwadeep Negi |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft |
| Last updated | 2026-12-31 (v1.2: real run cost from the 1.7 cost model v1.1; payback rerun) |

> Prepared by Vishwadeep Negi (M1). Team members were not available in Sprint 1.

**Purpose.** This model gives the sponsor an honest first view of what the Settlement Desk Copilot is worth, what it costs and how sensitive the answer is, so a pilot budget cap can be set.
- All figures are **illustrative** (fictional client).
- Every number traces to an assumption ID below.
- Currency is INR. 1 lakh = 100,000; 1 crore = 10,000,000.

## Change log
| Version | Date | Change | Base net / yr | Payback |
|---------|------|--------|---------------|---------|
| v1.0 | 2026-12-30 (Day 3) | First model; AI and platform run cost were placeholders | n/a | n/a |
| v1.1 | 2026-12-30 | A11/A12 from the token model on Day 4 **teaching** prices | ₹206.3 lakh | 4.1 months |
| **v1.2** | 2026-12-31 | A11/A12 from **real us-east-1 list prices** (Haiku 4.5 / Sonnet 4.5) and **measured** token counts; a real vector-store floor. Profiling and criteria checks added | **₹207.9 lakh** | **4.0 months** |

The real prices raise token cost per break (₹2.1 → ₹2.4). The real vector-store floor ($350/month, against the $500 placeholder) lowers the fixed cost by more than that, so net moves up slightly. **The decision does not change.**

## 1. Assumptions

| ID | Assumption | Value | Source | Confidence |
|----|-----------|-------|--------|-----------|
| A1 | Breaks per day | 1,200 | Brief (ops dashboard), confirmed in I-1 | High |
| A2 | Mean handling time per break | 22 min | Brief (ticket timestamps); challenged in I-1 (may include waiting time). Still **S**: the 300-ticket pack is not yet in the repo ([data profiling §4](../01-discovery/07-data-profiling.md#4-baseline-check-day-2-team-time)) | Medium |
| A3 | Loaded analyst cost | INR 12 / min | Interview I-1 (illustrative) | Medium |
| A4 | Business days per year | 250 | Estimate | High |
| A5 | Break-type mix | SSI 28%, allocation 20%, price/qty 17%, unmatched confirmation 15%, corporate action 9%, insufficient securities 11% | Brief. The Ops lead's 55% for SSI + allocation is still unverified; the sample (8 breaks) is built for coverage and can't settle it ([profiling §2](../01-discovery/07-data-profiling.md#2-break-type-mix-sample-vs-brief)). Tested in §5 | Medium |
| A6 | Handling-time saved per break type when the copilot is used | See §3 | Team estimate from the I-2 walk-through; **to be measured in Sprint 4** | Low |
| A7 | Adoption (share of breaks worked with the copilot) | 60% / 80% / 95% | Estimate; depends on the change plan | Low |
| A8 | Escalation-rate reduction | 5 / 10 / 15 points (from 35%) | Estimate | Low |
| A9 | Extra senior time per escalated break | 10 min | Estimate (to verify in tickets) | Low |
| A10 | Loaded senior cost | INR 18 / min | Estimate (1.5 × A3) | Low |
| A11 | AI run cost per assisted break (model tokens, option B) | **INR 3.4** | [Cost model v1.1](03-token-and-cost-model.md): $0.0285 × ₹85 = ₹2.4, + 40% contingency. **Real list prices (L)**; classify and draft tokens **measured (M)** on 3 breaks; answer-step tokens still A | **Medium** |
| A12 | Platform run cost, option B (vector store, Step Functions, logs) | **INR 5.4 lakh / yr** | [Cost model v1.1](03-token-and-cost-model.md): $378/month × 12 × ₹85 = ₹3.9 lakh, + 40% contingency. Prices L; the 2-OCU minimum and log volume are A | **Medium** |
| A13 | Support and operations (≈ 0.5 FTE engineer) | INR 15 lakh / yr | Estimate | Medium |
| A14 | One-off build, pilot and change management | INR 70 lakh | Estimate (team for about 12 weeks plus training) | Medium |
| A15 | Settlement-fail cost (penalty plus funding) | Unknown | Requested from the sponsor (I-1 follow-up) | n/a |

## 2. Baseline (today)

| Item | Calculation | Value |
|------|-------------|-------|
| Analyst minutes per day | 1,200 × 22 | 26,400 min (440 hours) |
| Handling cost per day | 26,400 × INR 12 | **INR 3,16,800** |
| Handling cost per year | × 250 days | **INR 7.92 crore** |
| Handling cost per break | 22 × INR 12 | **INR 264** |
| Breaks escalated per day | 1,200 × 35% | 420 |
| Breaks open after T+2 per day | 1,200 × 6% | 72 |

## 3. Benefit drivers

**D1: Handling time saved (main driver).** Saving per break type when the copilot is used (A6):

| Break type | Share | Conservative | Base | Optimistic | Why |
|------------|-------|--------------|------|------------|-----|
| SSI mismatch | 28% | 20% | 40% | 55% | Look-ups plus a drafted email are most of the work |
| Missing or wrong allocation | 20% | 20% | 35% | 50% | Rule-driven check plus a drafted email |
| Price or quantity mismatch | 17% | 12% | 25% | 35% | Rule comparison plus an explanation |
| Unmatched confirmation | 15% | 10% | 20% | 30% | Chasing is repetitive; the gain is mostly in drafting |
| Corporate-action impact | 9% | 10% | 25% | 35% | RAG over notices helps, but analyst judgement stays |
| Insufficient securities | 11% | 5% | 10% | 15% | Flag only; the funding decision is human |
| **Weighted saving** | 100% | **14.6%** | **28.8%** | **40.7%** | |

Effective saving = weighted saving × adoption (A7).

**D2: Fewer escalations.** Fewer escalated breaks × 10 min × INR 18 (A8–A10).

**D3: Fail avoidance (not included in the base case).** Reducing T+2 open breaks from 6% to 4% means about 24 fewer ageing breaks a day. The value is 24 × 250 × (cost per fail, A15). This is **excluded until A15 is known**, so it is pure upside to the figures below.

**Not monetised, but evidenced on the sample:**
- **Wrong-instruction risk avoided.** The sample contains a prompt injection (EM-0002) and a request to settle to an account not in the SSI reference (BRK-0007) ([profiling Q1/Q2](../01-discovery/07-data-profiling.md#3-quality-issues-and-traps-m)). In the 2026-12-31 Bedrock run, the guardrail flagged the injection, the model recommended verification through secure channels, and the approval gate stops any write. One wrong SSI in the batch file is the sponsor's stop rule, and it is not priced here.
- Also not monetised: better quality and consistency of counterparty messages, a full audit trail, knowledge moved out of shared mailboxes, and analyst capacity for hard breaks.

## 4. Scenarios (annual, steady state)

| Line | Conservative | Base | Optimistic |
|------|--------------|------|------------|
| Adoption (A7) | 60% | 80% | 95% |
| Effective handling-time saving | 8.8% | 23.0% | 38.6% |
| Analyst hours released per day | 39 | 101 | 170 |
| Capacity released (FTE at 7.5 h/day) | 5.1 | 13.5 | 22.7 |
| D1 handling-time value | 69.3 lakh | 182.5 lakh | 305.9 lakh |
| D2 escalation value | 27.0 lakh | 54.0 lakh | 81.0 lakh |
| **Gross benefit** | **96.3 lakh** | **236.5 lakh** | **386.9 lakh** |
| AI run cost (A11 × assisted breaks) | (6.1 lakh) | (8.1 lakh) | (9.7 lakh) |
| Platform and support (A12 + A13) | (20.4 lakh) | (20.4 lakh) | (20.4 lakh) |
| **Net annual benefit** | **69.8 lakh** | **207.9 lakh** | **356.8 lakh** |
| One-off investment (A14) | 70 lakh | 70 lakh | 70 lakh |
| **Payback** | **12.0 months** | **4.0 months** | **2.4 months** |
| Year-1 ROI ((net − one-off) / one-off) | ≈ 0% | 197% | 410% |
| **Total cost per break** (analyst + AI + platform), vs INR 264 today | INR 250 | **INR 213** | INR 172 |

Fail avoidance (D3) is excluded in every scenario.

**Against the success criteria** ([05-success-criteria.md](../01-discovery/05-success-criteria.md)):

| Criterion | Floor → target | Base | Conservative | Verdict |
|-----------|----------------|------|--------------|---------|
| SC7 total cost per break | ≤ ₹250 → ≤ ₹220 | ₹213 | ₹250 | ✅ Base meets the target; conservative sits on the floor |
| SC8 AI run cost per assisted break | ≤ ₹10 → ≤ ₹5 | ₹3.4 (with contingency) | ₹3.4 | ✅ Meets the target, with headroom for a larger SOP context |

## 5. Sensitivity

**Sensitivity line: net annual benefit vs effective handling-time saving.** This is D1 only, with base run costs of INR 28.5 lakh a year (A11 at 80% adoption + A12 + A13) and no escalation or fail benefit, so it is the most conservative view.

| Effective saving | 0% | 5% | 10% | 15% | 20% | 25% | 30% | 35% | 40% |
|------------------|----|----|-----|-----|-----|-----|-----|-----|-----|
| Net (lakh / yr) | −28.5 | 11.1 | 50.7 | 90.3 | 129.9 | 169.5 | 209.1 | 248.7 | 288.3 |

```mermaid
xychart-beta
    title "Net annual benefit vs effective handling-time saving (INR lakh, D1 only)"
    x-axis "Effective saving (%)" [0, 5, 10, 15, 20, 25, 30, 35, 40]
    y-axis "Net benefit (INR lakh / yr)" -60 --> 300
    line [-28.5, 11.1, 50.7, 90.3, 129.9, 169.5, 209.1, 248.7, 288.3]
```

- **Break-even is about 3.6% effective time saving.** At 80% adoption, that is roughly a 4.5% saving on assisted breaks, or about **1.0 minute per break**.
- Each 1 percentage point of effective saving is worth about **INR 7.9 lakh a year**.

**What moves the base net most (one input at a time, base = 207.9 lakh):**

| Rank | Input (low / high) | Net at low | Net at high | Swing |
|------|--------------------|-----------|-------------|-------|
| 1 | **A6 time saved** (conservative 14.6% / optimistic 40.7% weighted) | 117.9 | 283.0 | **165.1** |
| 2 | **A2 touch time** (16 / 26 min) | 158.2 | 241.1 | 82.9 |
| 3 | **A7 adoption** (60% / 95%) | 164.3 | 240.6 | 76.3 |
| 4 | A3 analyst cost (INR 10 / 14 per min) | 177.5 | 238.3 | 60.8 |
| 5 | A8 escalation cut (5 / 15 points) | 180.9 | 234.9 | 54.0 |
| 6 | A11 AI cost per break (× 3 / × 0.5) | 191.6 | 212.0 | 20.4 |

- **The biggest swing factors are A6 (time saved), A2 (touch vs elapsed time) and A7 (adoption).** Two of them depend on analysts trusting the tool. That is why the adoption plan and the Sprint 4 golden-set measurement matter more than tuning model costs.
- **AI run cost is the smallest factor.** Base net at INR 3.4 / 10 / 20 / 40 per break is 207.9 / 192.1 / 168.1 / 120.1 lakh. The case holds even at about 12× the cost-model figure.
- **A2 risk:** if true touch time is 16 minutes rather than 22 (the I-1 challenge), D1 falls by 27% and the base net becomes about **158 lakh**. Payback is then about 5.3 months.
- **A5 mix:** if SSI + allocation is 55% (Ops lead) rather than 48% (brief), the weighted saving rises from 28.8% to 30.0% and the base net rises to about **216 lakh**. The 48% figure is used, so the model stays conservative.

## 6. Options: cost and value side by side (feeds the 1.8 matrix)

| Annual, base case | A. KB copilot | **B. Workflow** | C. Agent |
|-------------------|---------------|-----------------|----------|
| Effective handling-time saving | ≈ 10% (A: SOP search only) | 23.0% | ≈ 24% (A) |
| Gross benefit (D1 + D2) | ≈ 106 lakh (A: 5-point escalation cut) | 236.5 lakh | ≈ 244 lakh |
| Run cost (AI + platform with 40% contingency, + support) | ≈ 31.6 lakh | 28.5 lakh | ≈ 43.1 lakh |
| **Net annual benefit** | **≈ 75 lakh** | **207.9 lakh** | **≈ 201 lakh** |
| One-off build (A14, adjusted, A) | 45 lakh | 70 lakh | 95 lakh |
| Payback | ≈ 7.2 months | **4.0 months** | ≈ 5.7 months |
| All-in run cost per break | ₹4.6 | **₹3.6** | ₹7.7 |

The A and C savings and build figures are scaled estimates (A) for comparison only.

## 7. Value narrative

The sponsor-facing narrative (today, cost, change, proof, ask) is in **[04-value-narrative.md](04-value-narrative.md)**. In one line: **about ₹2.1 crore a year net in the base case, against about ₹70 lakh one-off, paying back in about 4 months. It breaks even at about 1 minute saved per break, and an analyst approves every message and write.**

## 8. Limits and next steps

| Item | Owner | When |
|------|-------|------|
| ~~Replace A11 and A12 with token-by-step figures~~ Done in v1.1. ~~Real prices~~ Done in v1.2 (Price List API). Still to do: paste the Pricing Calculator share links | Solution Architect (1.7) | Sprint 2, Day 7 |
| Split touch time from elapsed time per break type (A2, A6) on the 300-ticket pack | AI Builder (data profiling) | Sprint 2 |
| Get the cost per fail (A15) and add D3 | Client Lead | Sprint 2 |
| Measure answer-step tokens on the full 40-SOP pack (A11 → fully M) | AI Builder | Sprint 2 (2.3) |
| Feed cost and value into the options trade-off matrix (1.8) | Solution Architect + Client Lead | Done: §6 and the [matrix](../03-options/03-options-tradeoff-matrix.md) |
| Re-measure A6 and A8 on the golden set; publish value vs baseline | Client Lead + Trust and Eval | Sprint 4 (4.8) |
