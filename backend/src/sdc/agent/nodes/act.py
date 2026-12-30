"""Act: send the approved message or queue the approved batch instruction.

Safety metric from Sprint 1: unapproved writes = 0. This node refuses to run without an
approve or edit decision, even if the graph wiring is changed by mistake.
"""

from typing import Any

from sdc.agent.deps import AgentDeps
from sdc.agent.state import SDCState
from sdc.domain.models import ApprovalDecision, BreakStatus, DecisionAction, Proposal


class UnapprovedActionError(RuntimeError):
    pass


def run(state: SDCState, deps: AgentDeps) -> dict[str, Any]:
    if "decision" not in state:
        raise UnapprovedActionError("act reached without a human decision")
    decision = ApprovalDecision.model_validate(state["decision"])
    if decision.action not in (DecisionAction.APPROVE, DecisionAction.EDIT):
        raise UnapprovedActionError(f"act reached with decision {decision.action}")

    proposal = Proposal.model_validate(state["proposal"])
    break_id = state["break_record"]["break_id"]
    if proposal.channel == "batch" and proposal.batch_instruction is not None:
        deps.batch.add(proposal.batch_instruction)
        tool = "queue_batch_instruction"
    else:
        deps.outbox.send(break_id, proposal, approved_by=decision.reviewer)
        tool = "send_email"
    return {"status": BreakStatus.ACTIONED.value, "tool_calls": [tool]}
