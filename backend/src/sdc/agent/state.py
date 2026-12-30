"""Typed graph state (Increment 2.6).

Values are JSON-friendly dicts (`model_dump(mode="json")`) so any checkpointer can store
them. Rebuild the Pydantic models inside nodes with `Model.model_validate(...)`.
"""

from operator import add
from typing import Annotated, Any, TypedDict


class SDCState(TypedDict, total=False):
    break_record: dict[str, Any]  # Break
    risk_flags: list[str]
    triage: dict[str, Any]  # TriageResult
    extracted: dict[str, Any]
    citations: list[dict[str, Any]]  # list[Citation]
    lookups: dict[str, Any]  # {"trade": ..., "ssi": ..., "checks": ...}
    proposal: dict[str, Any]  # Proposal
    decision: dict[str, Any]  # ApprovalDecision
    status: str  # BreakStatus
    escalation_reason: str
    halted: bool

    # Accumulating fields: each node appends, never overwrites
    tool_calls: Annotated[list[str], add]
    trace: Annotated[list[str], add]  # node names in execution order
    steps: int
