# evals/

Eval datasets and scripts. Strategy, rubrics and reports are in [../docs/06-eval/](../docs/06-eval/).

| File | Contents | Increment |
|------|----------|-----------|
| `golden_qa_v0.jsonl` | 20 SOP questions with the expected answer and citation | 2.5 |
| `golden_set.jsonl` | 40 cases (28 typical, 6 edge, 6 adversarial): expected break type, tools, cited SOP, approval required | 4.1 |
| `run_evals.py` | Offline evals (RAG metrics, agent trajectory, LLM-as-judge) with scores pushed to Langfuse | 4.2 |

From Sprint 4 on, CI runs `run_evals.py` and blocks a PR that changes prompts or retrieval if the evals fail.
