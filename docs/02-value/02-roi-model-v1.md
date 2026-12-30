# ROI model v1 and value narrative

| Field | Value |
|-------|-------|
| Increment | 1.6 (ROI part; process maps are in [01-process-maps.md](01-process-maps.md)) |
| Sprint | 1 |
| Owner (role / member) | Client Lead / M1 Vishwadeep Negi |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft |
| Last updated | 2026-12-30 (v1.1: A11/A12 replaced with the 1.7 cost model; payback rerun) |

> Prepared by Vishwadeep Negi (M1). Team members were not available in Sprint 1.

**Purpose.** Give the sponsor an honest first view of what the Settlement Desk Copilot is worth, what it costs and how sensitive the answer is, so a pilot budget cap can be set. All figures are **illustrative** (fictional client). Every number traces to an assumption ID below. Currency is INR. 1 lakh = 100,000; 1 crore = 10,000,000.

## 1. Assumptions

| ID | Assumption | Value | Source | Confidence |
|----|-----------|-------|--------|-----------|
| A1 | Breaks per day | 1,200 | Brief (ops dashboard), confirmed in I-1 | High |
| A2 | Mean handling time per break | 22 min | Brief (ticket timestamps); challenged in I-1 (may include waiting time) | Medium |
| A3 | Loaded analyst cost | INR 12 / min | Interview I-1 (illustrative) | Medium |
| A4 | Business days per year | 250 | Estimate | High |
| A5 | Break-type mix | SSI 28%, allocation 20%, price/qty 17%, unmatched confirmation 15%, corporate action 9%, insufficient securities 11% | Brief (the Ops lead's 55% for SSI + allocation is still to be verified; see [interview notes](../01-discovery/02-interview-notes.md#discrepancy-to-resolve)) | Medium |
| A6 | Handling-time saved per break type when the copilot is used | See §3 | Team estimate from I-2 walk-through; **to be measured in Sprint 4** | Low |
| A7 | Adoption (share of breaks worked with the copilot) | 60% / 80% / 95% | Estimate; depends on the change plan | Low |
| A8 | Escalation-rate reduction | 5 / 10 / 15 points (from 35%) | Estimate | Low |
| A9 | Extra senior time per escalated break | 10 min | Estimate (to verify in tickets) | Low |
| A10 | Loaded senior cost | INR 18 / min | Estimate (1.5 × A3) | Low |
| A11 | AI run cost per assisted break (model tokens, option B) | INR 3.0 | [Token and cost model (1.7)](03-token-and-cost-model.md): $0.025 × ₹85 = ₹2.1, + 40% contingency. Day 4 teaching prices until the calculator links are added | Low–Medium |
| A12 | Platform run cost, option B (vector store floor, Step Functions, logs) | INR 8.0 lakh / yr | [Token and cost model (1.7)](03-token-and-cost-model.md): $557/month × 12 × ₹85 = ₹5.7 lakh, + 40% contingency. Vector store floor still a placeholder | Low–Medium |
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

**D3: Fail avoidance (not included in the base case).** Reducing T+2 open breaks from 6% to 4% means about 24 fewer ageing breaks a day. The value is 24 × 250 × (cost per fail, A15). This is **excluded until A15 is known**. It is pure upside to the figures below.

**Not monetised:** better quality and consistency of counterparty messages, a full audit trail, knowledge moved out of shared mailboxes, and analyst capacity for hard breaks.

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
| AI run cost (A11) | (5.4 lakh) | (7.2 lakh) | (8.6 lakh) |
| Platform and support (A12 + A13) | (23.0 lakh) | (23.0 lakh) | (23.0 lakh) |
| **Net annual benefit** | **67.9 lakh** | **206.3 lakh** | **355.3 lakh** |
| One-off investment (A14) | 70 lakh | 70 lakh | 70 lakh |
| **Payback** | **12.4 months** | **4.1 months** | **2.4 months** |
| Year-1 ROI ((net − one-off) / one-off) | −3% | 195% | 408% |
| **Total cost per break** (analyst plus AI plus platform), vs INR 264 today | INR 250 | **INR 213** | INR 173 |

Fail avoidance (D3) is excluded in every scenario.

## 5. Sensitivity

**Sensitivity line: net annual benefit vs effective handling-time saving.** This is D1 only, with base run costs of INR 30.2 lakh a year (A11 at 80% adoption + A12 + A13) and no escalation or fail benefit, so it is the most conservative view.

| Effective saving | 0% | 5% | 10% | 15% | 20% | 25% | 30% | 35% | 40% |
|------------------|----|----|-----|-----|-----|-----|-----|-----|-----|
| Net (lakh / yr) | −30.2 | 9.4 | 49.0 | 88.6 | 128.2 | 167.8 | 207.4 | 247.0 | 286.6 |

```mermaid
xychart-beta
    title "Net annual benefit vs effective handling-time saving (INR lakh, D1 only)"
    x-axis "Effective saving (%)" [0, 5, 10, 15, 20, 25, 30, 35, 40]
    y-axis "Net benefit (INR lakh / yr)" -60 --> 300
    line [-30.2, 9.4, 49.0, 88.6, 128.2, 167.8, 207.4, 247.0, 286.6]
```

- **Break-even is about 3.8% effective time saving.** At 80% adoption, that is roughly a 4.8% saving on assisted breaks, or about 1.1 minutes per break.
- Each 1 percentage point of effective saving is worth about **INR 7.9 lakh a year**.
- **AI run cost** is a minor factor. In the base case, net benefit at INR 3 / 10 / 20 / 40 per break is 206.3 / 189.5 / 165.5 / 117.5 lakh. Even at 13× the cost-model figure, the case holds. Option C's higher token cost (₹4.9 + contingency ≈ ₹6.9) would lower the base net by about 9 lakh.
- **The biggest swing factors are A6 (time saved) and A7 (adoption).** Both depend on analysts trusting the tool. This is why the adoption plan and the Sprint 4 golden-set measurement matter more than tuning model costs.
- **A2 risk:** if true touch time is lower than 22 minutes (I-1 challenge), the value scales down in proportion. For example, 16 minutes of touch time cuts D1 by 27%, and the base net becomes about 157 lakh.

## 6. Value narrative (for the Day 6 readout)

> Today the desk spends about **440 analyst-hours a day, roughly INR 7.9 crore a year**, clearing about 1,200 breaks, and about 72 a day still age past T+2. Most of that time is spent looking things up and drafting emails, not making judgements.
>
> The copilot does the look-ups, cites the right SOP and drafts the counterparty message. **An analyst approves every message and every batch line, so four-eyes and the batch-only core are respected and unapproved writes stay at zero.**
>
> In the base case, it frees about **100 analyst-hours a day (about 13 FTE of capacity)** and takes total cost per break from **INR 264 to about INR 213**. It returns about **INR 2.1 crore a year net** against about INR 70 lakh one-off, which pays back in about **4 months**. It breaks even at under 4% time saved. Fewer fails are upside on top of this.
>
> That capacity goes to the hard breaks: corporate actions, funding and borrow decisions, and counterparty relationships. **This is not a headcount play.** Analysts keep control.

## 7. Limits and next steps

| Item | Owner | When |
|------|-------|------|
| ~~Replace A11 and A12 with token-by-step figures~~ Done in v1.1. Still to do: swap the teaching prices for the Pricing Calculator links | Solution Architect (1.7) | Sprint 2, Day 7 |
| Split touch time from elapsed time per break type (A2, A6) | AI Builder (data profiling) | Day 3 |
| Get the cost per fail (A15) and add D3 | Client Lead | Day 3 |
| Feed cost and value into the options trade-off matrix (1.8) | Solution Architect + Client Lead | Day 5 |
| Re-measure A6 and A8 on the golden set; publish value vs baseline | Client Lead + Trust and Eval | Sprint 4 (4.8) |
