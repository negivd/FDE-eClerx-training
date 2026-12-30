"""LangGraph agent for break triage with a human approval gate (Increments 2.6, 2.8).

    intake -> classify -> extract -> retrieve_sop -> lookup -> propose -> approve -> act -> log
                 |                                     |                     |
                 +------------> escalate <-------------+          reject ----+--> log
                                   |
                                   +--> log

- Step budget: each node counts one step. Past `deps.max_steps` the run halts and goes to `log`.
- `approve` interrupts the graph; a checkpointer is required to pause and resume.
- `act` is the only node with side effects.
"""

from collections.abc import Callable
from typing import Any

from langgraph.checkpoint.base import BaseCheckpointSaver
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.state import CompiledStateGraph

from sdc.agent.deps import AgentDeps
from sdc.agent.nodes import (
    act,
    approve,
    classify,
    escalate,
    extract,
    intake,
    log,
    lookup,
    propose,
    retrieve_sop,
)
from sdc.agent.state import SDCState
from sdc.domain.models import BreakStatus, DecisionAction

NodeFn = Callable[[SDCState, AgentDeps], dict[str, Any]]

PIPELINE: list[tuple[str, NodeFn]] = [
    ("intake", intake.run),
    ("classify", classify.run),
    ("extract", extract.run),
    ("retrieve_sop", retrieve_sop.run),
    ("lookup", lookup.run),
    ("propose", propose.run),
    ("approve", approve.run),
    ("act", act.run),
]


def _budgeted(name: str, fn: NodeFn, deps: AgentDeps) -> Callable[[SDCState], dict[str, Any]]:
    def node(state: SDCState) -> dict[str, Any]:
        steps = state.get("steps", 0)
        if steps >= deps.max_steps:
            return {
                "halted": True,
                "status": BreakStatus.BUDGET_EXCEEDED.value,
                "escalation_reason": f"step budget of {deps.max_steps} exceeded before {name}",
            }
        update = fn(state, deps)
        return {**update, "steps": steps + 1, "trace": [name]}

    return node


def _route_after(name: str, default: str) -> Callable[[SDCState], str]:
    def route(state: SDCState) -> str:
        if state.get("halted"):
            return "log"
        if name in {"classify", "lookup"} and state.get("escalation_reason"):
            return "escalate"
        if name == "approve" and state["decision"]["action"] == DecisionAction.REJECT:
            return "log"
        return default

    return route


def build_graph(
    deps: AgentDeps, checkpointer: BaseCheckpointSaver | None = None
) -> CompiledStateGraph:
    graph = StateGraph(SDCState)
    for name, fn in PIPELINE:
        graph.add_node(name, _budgeted(name, fn, deps))
    graph.add_node("escalate", _budgeted("escalate", escalate.run, deps))
    graph.add_node(
        "log", lambda s: log.run(s, deps)
    )  # never budgeted: the run must always terminate cleanly

    graph.add_edge(START, "intake")
    names = [n for n, _ in PIPELINE]
    for name, nxt in zip(names, [*names[1:], "log"], strict=True):
        graph.add_conditional_edges(name, _route_after(name, nxt))
    graph.add_edge("escalate", "log")
    graph.add_edge("log", END)

    return graph.compile(checkpointer=checkpointer or InMemorySaver())
