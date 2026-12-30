"""Log: record the decision and the trace. Always the last node."""

from typing import Any

from sdc.agent.deps import AgentDeps
from sdc.agent.state import SDCState
from sdc.observability.tracing import log_event


def run(state: SDCState, deps: AgentDeps) -> dict[str, Any]:
    log_event(
        "agent.run_complete",
        break_id=state["break_record"]["break_id"],
        status=state.get("status"),
        break_type=state.get("triage", {}).get("break_type"),
        tool_calls=state.get("tool_calls", []),
        trace=state.get("trace", []),
        steps=state.get("steps", 0),
        reviewer=state.get("decision", {}).get("reviewer"),
    )
    return {}
