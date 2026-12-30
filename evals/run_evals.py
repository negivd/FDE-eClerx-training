"""Offline evals for the Settlement Desk Copilot (skeleton for Increments 2.5 and 4.2).

Runs offline by default (FakeLLM, local retriever, in-process mocks), so CI can run it:

    uv run --project backend python evals/run_evals.py [--min-score 0.8]

Metrics now:
  - retrieval hit rate on golden_qa_v0 (expected doc in top-k)
  - break-type accuracy, tool trajectory match, cited-SOP hit, outcome match on golden_set

TODO(Increment 4.2): RAG faithfulness / context precision (RAGAS or DeepEval), LLM-as-judge
on message quality, and push scores to Langfuse (Increment 4.3).
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from sdc.agent.deps import AgentDeps
from sdc.agent.graph import build_graph
from sdc.config import get_settings
from sdc.integrations.outbox import Outbox
from sdc.integrations.settlement_batch import BatchQueue
from sdc.llm.client import FakeLLM
from sdc.rag.retriever import LocalKeywordRetriever
from sdc.services.break_service import BreakRepository
from sdc.tools import LookupTools

EVALS_DIR = Path(__file__).resolve().parent


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def eval_retrieval(retriever: LocalKeywordRetriever, k: int = 3) -> float:
    rows = load_jsonl(EVALS_DIR / "golden_qa_v0.jsonl")
    hits = sum(
        any(c.doc_id == row["doc_id"] for c in retriever.retrieve(row["question"], k))
        for row in rows
    )
    return hits / len(rows)


def eval_agent(deps: AgentDeps, repo: BreakRepository) -> list[dict[str, Any]]:
    graph = build_graph(deps)
    results = []
    for case in load_jsonl(EVALS_DIR / "golden_set.jsonl"):
        config = {"configurable": {"thread_id": case["case_id"]}}
        graph.invoke({"break_record": repo.get(case["break_id"]).model_dump(mode="json")}, config)
        values = graph.get_state(config).values
        cited = {c["doc_id"] for c in values.get("citations", [])}
        results.append(
            {
                "case_id": case["case_id"],
                "kind": case["kind"],
                "break_type": values["triage"]["break_type"] == case["expected_break_type"],
                "tools": values.get("tool_calls", []) == case["expected_tools"],
                "cited_sop": case["cited_sop"] is None or case["cited_sop"] in cited,
                "outcome": values.get("status") == case["expected_status"],
            }
        )
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--min-score", type=float, default=0.8)
    args = parser.parse_args()

    settings = get_settings()
    retriever = LocalKeywordRetriever.from_dir(settings.data_dir / "sops")
    deps = AgentDeps(
        llm=FakeLLM(),
        retriever=retriever,
        tools=LookupTools.from_data_dir(settings.data_dir),
        outbox=Outbox(),
        batch=BatchQueue(settings.var_dir / "eval-batch"),
    )
    repo = BreakRepository.from_data_dir(settings.data_dir)

    scores = {"retrieval_hit_rate": eval_retrieval(retriever)}
    results = eval_agent(deps, repo)
    for metric in ("break_type", "tools", "cited_sop", "outcome"):
        scores[f"{metric}_accuracy"] = sum(r[metric] for r in results) / len(results)

    print(f"{'case':8} {'kind':12} break_type tools cited_sop outcome")
    for r in results:
        flags = " ".join(
            f"{'ok' if r[m] else 'FAIL':>9}"
            for m in ("break_type", "tools", "cited_sop", "outcome")
        )
        print(f"{r['case_id']:8} {r['kind']:12} {flags}")
    print()
    for name, value in scores.items():
        print(f"{name:24} {value:.2f}")

    failing = {k: v for k, v in scores.items() if v < args.min_score}
    if failing:
        print(f"\nFAIL: below --min-score {args.min_score}: {', '.join(failing)}")
        return 1
    print(f"\nPASS: all metrics >= {args.min_score}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
