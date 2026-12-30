"""Propose: decide the resolution and draft the message (nothing is sent here)."""

from typing import Any

from sdc.agent import prompts
from sdc.agent.deps import AgentDeps
from sdc.agent.state import SDCState
from sdc.domain.models import (
    BatchInstruction,
    Break,
    BreakStatus,
    BreakType,
    Citation,
    DraftMessage,
    Proposal,
)
from sdc.guardrails.redaction import redact

_SUMMARIES: dict[BreakType, str] = {
    BreakType.SSI_MISMATCH: (
        "Please confirm the standing settlement instructions for trade {trade_id}."
    ),
    BreakType.MISSING_OR_WRONG_ALLOCATION: "Trade {trade_id} is held pending allocation details.",
    BreakType.PRICE_OR_QUANTITY_MISMATCH: (
        "Please review the {field} on trade {trade_id}: we booked {our}, you confirmed {their}."
    ),
    BreakType.UNMATCHED_CONFIRMATION: (
        "Please affirm trade {trade_id} before the settlement cut-off."
    ),
    BreakType.CORPORATE_ACTION_IMPACT: (
        "Please review the corporate action entitlement on trade {trade_id}: "
        "we hold {our}, you show {their}."
    ),
}


def run(state: SDCState, deps: AgentDeps) -> dict[str, Any]:
    brk = Break.model_validate(state["break_record"])
    break_type = BreakType(state["triage"]["break_type"])
    summary = _SUMMARIES.get(break_type, "Please review trade {trade_id}.").format(
        trade_id=brk.trade_id, field=brk.field, our=brk.our_value, their=brk.their_value
    )
    citations = [Citation.model_validate(c) for c in state.get("citations", [])]
    sop_context = "\n".join(f"[{c.doc_id} / {c.section}] {c.snippet}" for c in citations)

    draft = deps.llm.converse_json(
        prompts.DRAFT_SYSTEM,
        prompts.draft_user_prompt(summary, sop_context, str(state.get("lookups", {}))),
        DraftMessage,
    ).output

    instruction = None
    channel = "email"
    if break_type is BreakType.MISSING_OR_WRONG_ALLOCATION:
        # Allocation fixes go to the Settlement Core in the daily batch file (Increment 3.4).
        channel = "batch"
        instruction = BatchInstruction(
            break_id=brk.break_id,
            trade_id=brk.trade_id,
            action="HOLD_FOR_ALLOCATION",
            field=brk.field or "allocation",
            value=brk.our_value,
        )

    proposal = Proposal(
        channel=channel,
        summary=summary,
        subject=redact(f"[{brk.trade_id}] {draft.subject}"),
        body=redact(draft.body),
        batch_instruction=instruction,
    )
    return {
        "proposal": proposal.model_dump(mode="json"),
        "status": BreakStatus.AWAITING_APPROVAL.value,
    }
