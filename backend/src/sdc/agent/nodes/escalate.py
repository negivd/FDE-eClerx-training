"""Escalate: hand the break to a senior analyst when the copilot should not proceed."""

from typing import Any

from sdc.agent.deps import AgentDeps
from sdc.agent.state import SDCState
from sdc.domain.models import BreakStatus


def run(state: SDCState, deps: AgentDeps) -> dict[str, Any]:
    reason = state.get("escalation_reason") or "escalated by routing rules"
    return {"status": BreakStatus.ESCALATED.value, "escalation_reason": reason}
