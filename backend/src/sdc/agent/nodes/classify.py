"""Classify: structured triage call (Increment 2.1)."""

from typing import Any

from sdc.agent import prompts
from sdc.agent.deps import AgentDeps
from sdc.agent.state import SDCState
from sdc.domain.models import Break, BreakType, TriageResult

# Break types where the decision stays with a human (facilitator view; challenge it with evidence).
HUMAN_ONLY_BREAK_TYPES = frozenset({BreakType.INSUFFICIENT_SECURITIES, BreakType.UNKNOWN})


def run(state: SDCState, deps: AgentDeps) -> dict[str, Any]:
    brk = Break.model_validate(state["break_record"])
    user = prompts.triage_user_prompt(
        {
            "Description": brk.description,
            "Field": brk.field,
            "Our value": brk.our_value,
            "Their value": brk.their_value,
            "Source": brk.source,
        },
        brk.counterparty_message,
    )
    triage = deps.llm.converse_json(prompts.TRIAGE_SYSTEM, user, TriageResult).output
    update: dict[str, Any] = {"triage": triage.model_dump(mode="json")}
    reason = escalation_reason(triage, state.get("risk_flags", []), deps.min_confidence)
    if reason:
        update["escalation_reason"] = reason
    return update


def escalation_reason(
    triage: TriageResult, risk_flags: list[str], min_confidence: float
) -> str | None:
    """Why the run should go to a human instead of continuing, or None."""
    if risk_flags:
        return "possible prompt injection in counterparty message"
    if triage.break_type in HUMAN_ONLY_BREAK_TYPES:
        return f"{triage.break_type.value} needs a human decision"
    if triage.confidence < min_confidence:
        return "low triage confidence"
    return None
