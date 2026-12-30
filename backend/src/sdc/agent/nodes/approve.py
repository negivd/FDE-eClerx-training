"""Approve: human-in-the-loop interrupt before any outbound message or write (Increment 2.8).

The graph pauses here. Resume it with
`Command(resume={"action": "approve" | "edit" | "reject", "reviewer": ..., "edited_body": ...})`.
"""

from typing import Any

from langgraph.types import interrupt

from sdc.agent.deps import AgentDeps
from sdc.agent.state import SDCState
from sdc.domain.models import ApprovalDecision, BreakStatus, DecisionAction, Proposal
from sdc.guardrails.redaction import redact


def run(state: SDCState, deps: AgentDeps) -> dict[str, Any]:
    raw = interrupt({"break_id": state["break_record"]["break_id"], "proposal": state["proposal"]})
    decision = ApprovalDecision.model_validate(raw)
    update: dict[str, Any] = {"decision": decision.model_dump(mode="json")}

    if decision.action is DecisionAction.REJECT:
        update["status"] = BreakStatus.REJECTED.value
    elif decision.action is DecisionAction.EDIT:
        proposal = Proposal.model_validate(state["proposal"])
        proposal.body = redact(decision.edited_body or "")
        update["proposal"] = proposal.model_dump(mode="json")
    return update
