"""Domain models shared by the agent and the API.

Mirrored by hand in `frontend/src/api/types.ts`: keep them in sync.
"""

from datetime import date, datetime
from enum import StrEnum
from typing import Any, Literal, Self

from pydantic import BaseModel, Field, model_validator


class BreakType(StrEnum):
    """The six break types the desk sees (brief, section 1), plus `unknown`."""

    SSI_MISMATCH = "ssi_mismatch"
    MISSING_OR_WRONG_ALLOCATION = "missing_or_wrong_allocation"
    PRICE_OR_QUANTITY_MISMATCH = "price_or_quantity_mismatch"
    UNMATCHED_CONFIRMATION = "unmatched_confirmation"
    CORPORATE_ACTION_IMPACT = "corporate_action_impact"
    INSUFFICIENT_SECURITIES = "insufficient_securities"
    UNKNOWN = "unknown"


class Severity(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class BreakStatus(StrEnum):
    NEW = "new"
    AWAITING_APPROVAL = "awaiting_approval"
    ACTIONED = "actioned"
    REJECTED = "rejected"
    ESCALATED = "escalated"
    BUDGET_EXCEEDED = "budget_exceeded"


# --- Reference data (mock trade capture and SSI database) -------------------------------


class Trade(BaseModel):
    trade_id: str
    trade_date: date
    settle_date: date
    isin: str
    instrument: str
    side: Literal["BUY", "SELL"]
    quantity: int
    price: float
    currency: str
    counterparty_id: str
    account_id: str
    status: str


class SSI(BaseModel):
    """Standing settlement instructions. `account_number` is CONFIDENTIAL: mask before display."""

    counterparty_id: str
    counterparty_name: str
    custodian: str
    bic: str
    account_number: str
    place_of_settlement: str
    valid_from: date


# --- Breaks and agent outputs -----------------------------------------------------------


class Break(BaseModel):
    break_id: str
    trade_id: str
    counterparty_id: str
    raised_at: datetime
    source: Literal["break_file", "email"]
    description: str
    field: str = ""
    our_value: str = ""
    their_value: str = ""
    email_id: str | None = None
    counterparty_message: str | None = None  # email body, attached by the repository
    status: BreakStatus = BreakStatus.NEW


class TriageResult(BaseModel):
    """Structured triage output (Increment 2.1): the LLM must return exactly this JSON."""

    break_type: BreakType
    severity: Severity
    missing_fields: list[str] = Field(default_factory=list)
    next_step: str
    confidence: float = Field(ge=0.0, le=1.0)
    rationale: str = ""


class DraftMessage(BaseModel):
    """LLM output for the counterparty message draft."""

    subject: str
    body: str


class Citation(BaseModel):
    doc_id: str
    section: str
    snippet: str
    score: float


class BatchInstruction(BaseModel):
    """One instruction line for the legacy Settlement Core batch file (Increment 3.4)."""

    break_id: str
    trade_id: str
    action: str
    field: str
    value: str


class Proposal(BaseModel):
    channel: Literal["email", "batch"]
    summary: str
    subject: str
    body: str
    batch_instruction: BatchInstruction | None = None
    requires_approval: bool = True  # always True: four-eyes on every outbound message and write


class DecisionAction(StrEnum):
    APPROVE = "approve"
    EDIT = "edit"
    REJECT = "reject"


class ApprovalDecision(BaseModel):
    action: DecisionAction
    reviewer: str = "analyst"
    edited_body: str | None = None
    comment: str | None = None

    @model_validator(mode="after")
    def _edit_needs_body(self) -> Self:
        if self.action is DecisionAction.EDIT and not (self.edited_body or "").strip():
            raise ValueError("edited_body is required when action is 'edit'")
        return self


class CaseView(BaseModel):
    """Everything the ops console needs to show for one break's agent run."""

    break_record: Break
    status: BreakStatus
    triage: TriageResult | None = None
    citations: list[Citation] = Field(default_factory=list)
    lookups: dict[str, Any] = Field(default_factory=dict)
    proposal: Proposal | None = None
    decision: ApprovalDecision | None = None
    escalation_reason: str | None = None
    risk_flags: list[str] = Field(default_factory=list)
    tool_calls: list[str] = Field(default_factory=list)
    steps: int = 0
