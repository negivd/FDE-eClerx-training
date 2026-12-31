# 06 · Eval

How we know the copilot is right and safe, measured against the Sprint 1 success criteria. Datasets and scripts are in [../evals/](../../evals/). This folder holds the strategy, rubrics and reports.

**Sprint 1 (metrics), Sprint 2 (baseline), Sprint 4 (main)** · **Owner:** Trust and Eval · **Contributors:** Client Lead (golden Q&A with the SME), AI Builder (prompt and retrieval fixes) · **Reviewer:** a different role

## Documents expected

| File | Increment | Contents |
|------|-----------|----------|
| `01-eval-strategy-and-metric-map.md` | 1.4 | Success criterion → metric → baseline → target → method → dataset. Eval layers and tooling (RAGAS or DeepEval, Langfuse). |
| `02-golden-qa-v0.md` | 2.5 | 20 SOP questions with the expected answer and the cited document and section |
| `03-retrieval-baseline.md` | 2.5 | Hit rate and answer quality on golden Q&A v0: the starting point for Sprint 4 |
| `04-golden-set-v1-spec.md` | 4.1 | 40 cases (28 typical, 6 edge, 6 adversarial), each labelled with expected break type, tools, cited SOP and whether approval is required. Labelling guide. |
| `05-message-rubric.md` | 4.2 | LLM-as-judge rubric for counterparty message quality, and judge calibration against human scores |
| `06-offline-eval-report.md` | 4.2 | RAG metrics (faithfulness, context precision), agent trajectory (right tools, right order, within the step budget), judge scores. Each shown against the Sprint 1 targets. |
| `07-prompt-v1-vs-v2.md` | 4.4 | Golden set comparison in Langfuse, with at least one measured improvement |
| `08-gap-closure.md` | 4.5 | The top 2 gaps by user impact, fixed and re-measured |
| `09-final-eval-report.md` | Sprint 4 | Baseline vs result for every criterion, cost and latency per break, known gaps, what we did not test |

## Done when (Sprint 4 exit gate)
- The eval report measures the success criteria with honest numbers and states the known gaps.
