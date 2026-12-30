import pytest
from pydantic import ValidationError

from sdc.domain.models import ApprovalDecision, BreakType, TriageResult


def test_six_break_types_plus_unknown() -> None:
    assert len(BreakType) == 7


def test_triage_confidence_bounds() -> None:
    with pytest.raises(ValidationError):
        TriageResult(break_type="ssi_mismatch", severity="high", next_step="x", confidence=1.5)


def test_edit_decision_requires_body() -> None:
    with pytest.raises(ValidationError):
        ApprovalDecision(action="edit")
    assert ApprovalDecision(action="edit", edited_body="ok").edited_body == "ok"
