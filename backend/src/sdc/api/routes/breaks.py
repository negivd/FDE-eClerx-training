"""Ops console API: break queue, agent triage and the human approval step."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from sdc.domain.models import ApprovalDecision, Break, CaseView
from sdc.services.break_service import (
    BreakNotFoundError,
    BreakService,
    NotAwaitingApprovalError,
    get_break_service,
)

router = APIRouter(prefix="/breaks", tags=["breaks"])
Service = Annotated[BreakService, Depends(get_break_service)]


def _not_found(break_id: str) -> HTTPException:
    return HTTPException(status.HTTP_404_NOT_FOUND, f"Break {break_id} not found")


@router.get("")
def list_breaks(service: Service) -> list[Break]:
    return service.list()


@router.get("/{break_id}")
def get_break(break_id: str, service: Service) -> Break:
    try:
        return service.get(break_id)
    except BreakNotFoundError:
        raise _not_found(break_id) from None


@router.get("/{break_id}/case")
def get_case(break_id: str, service: Service) -> CaseView:
    try:
        return service.case(break_id)
    except BreakNotFoundError:
        raise _not_found(break_id) from None


@router.post("/{break_id}/triage")
def triage_break(break_id: str, service: Service) -> CaseView:
    """Run the agent until it pauses for approval, escalates or finishes."""
    try:
        return service.triage(break_id)
    except BreakNotFoundError:
        raise _not_found(break_id) from None


@router.post("/{break_id}/decision")
def submit_decision(break_id: str, decision: ApprovalDecision, service: Service) -> CaseView:
    """Approve, edit or reject the proposed action. Nothing is sent or written before this."""
    try:
        return service.decide(break_id, decision)
    except BreakNotFoundError:
        raise _not_found(break_id) from None
    except NotAwaitingApprovalError:
        raise HTTPException(
            status.HTTP_409_CONFLICT, f"Break {break_id} is not awaiting approval"
        ) from None
