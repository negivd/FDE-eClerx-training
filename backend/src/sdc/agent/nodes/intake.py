"""Intake: validate the break record, redact it and screen untrusted text."""

from typing import Any

from sdc.agent.deps import AgentDeps
from sdc.agent.state import SDCState
from sdc.domain.models import Break
from sdc.guardrails.redaction import detect_prompt_injection, redact


def run(state: SDCState, deps: AgentDeps) -> dict[str, Any]:
    brk = Break.model_validate(state["break_record"])
    # Account numbers never travel further than this node in clear text.
    brk = brk.model_copy(
        update={
            "description": redact(brk.description),
            "our_value": redact(brk.our_value),
            "their_value": redact(brk.their_value),
            "counterparty_message": redact(brk.counterparty_message or "") or None,
        }
    )
    return {
        "break_record": brk.model_dump(mode="json"),
        "risk_flags": detect_prompt_injection(brk.counterparty_message),
    }
