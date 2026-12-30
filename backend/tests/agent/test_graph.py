from typing import Any

from langgraph.types import Command

from sdc.agent.deps import AgentDeps
from sdc.agent.graph import build_graph
from sdc.services.break_service import BreakRepository


def _start(deps: AgentDeps, repository: BreakRepository, break_id: str) -> tuple[Any, dict]:
    graph = build_graph(deps)
    config = {"configurable": {"thread_id": break_id}}
    graph.invoke({"break_record": repository.get(break_id).model_dump(mode="json")}, config)
    return graph, config


def test_graph_pauses_before_act(deps: AgentDeps, repository: BreakRepository) -> None:
    graph, config = _start(deps, repository, "BRK-0001")
    snapshot = graph.get_state(config)
    assert snapshot.next == ("approve",)
    assert snapshot.values["status"] == "awaiting_approval"
    assert deps.outbox.sent == [], "nothing is sent before approval"
    assert snapshot.values["tool_calls"] == ["get_trade", "get_ssi"]


def test_approve_sends_message(deps: AgentDeps, repository: BreakRepository) -> None:
    graph, config = _start(deps, repository, "BRK-0001")
    final = graph.invoke(Command(resume={"action": "approve", "reviewer": "M2"}), config)
    assert final["status"] == "actioned"
    assert len(deps.outbox.sent) == 1
    assert deps.outbox.sent[0]["approved_by"] == "M2"
    assert final["trace"][-2:] == ["approve", "act"]


def test_edit_replaces_body(deps: AgentDeps, repository: BreakRepository) -> None:
    graph, config = _start(deps, repository, "BRK-0003")
    edited = "Please amend the price to 276.10. Account 40045678901234."
    graph.invoke(Command(resume={"action": "edit", "edited_body": edited}), config)
    body = deps.outbox.sent[0]["body"]
    assert body.startswith("Please amend the price")
    assert "40045678901234" not in body, "edited text is redacted too"


def test_reject_skips_act(deps: AgentDeps, repository: BreakRepository) -> None:
    graph, config = _start(deps, repository, "BRK-0001")
    final = graph.invoke(Command(resume={"action": "reject", "comment": "wrong SSI"}), config)
    assert final["status"] == "rejected"
    assert "act" not in final["trace"]
    assert deps.outbox.sent == []


def test_allocation_goes_to_batch_after_approval(
    deps: AgentDeps, repository: BreakRepository
) -> None:
    graph, config = _start(deps, repository, "BRK-0002")
    assert deps.batch.pending == []
    graph.invoke(Command(resume={"action": "approve"}), config)
    assert [i.trade_id for i in deps.batch.pending] == ["T-1003"]


def test_unknown_break_escalates(deps: AgentDeps, repository: BreakRepository) -> None:
    graph, config = _start(deps, repository, "BRK-0008")
    values = graph.get_state(config).values
    assert values["status"] == "escalated"
    assert graph.get_state(config).next == ()


def test_step_budget_terminates_cleanly(deps: AgentDeps, repository: BreakRepository) -> None:
    deps.max_steps = 3
    graph, config = _start(deps, repository, "BRK-0001")
    values = graph.get_state(config).values
    assert values["status"] == "budget_exceeded"
    assert values["steps"] == 3
    assert graph.get_state(config).next == ()
    assert deps.outbox.sent == []
