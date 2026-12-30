"""Break repository and the agent runner behind the API.

Swap `BreakRepository` for a real store later; routes depend only on `BreakService`.
"""

import json
from pathlib import Path
from typing import Any
from uuid import uuid4

from langgraph.graph.state import CompiledStateGraph
from langgraph.types import Command

from sdc.agent.deps import AgentDeps
from sdc.agent.graph import build_graph
from sdc.config import get_settings
from sdc.domain.models import ApprovalDecision, Break, BreakStatus, CaseView
from sdc.guardrails.redaction import redact


class BreakNotFoundError(Exception):
    pass


class NotAwaitingApprovalError(Exception):
    pass


class BreakRepository:
    def __init__(self, breaks: list[Break]) -> None:
        self._items = {b.break_id: b for b in breaks}

    @classmethod
    def from_data_dir(cls, data_dir: Path) -> "BreakRepository":
        raw: list[dict[str, Any]] = json.loads((data_dir / "breaks.json").read_text())
        breaks = []
        for item in raw:
            brk = Break.model_validate(item)
            if brk.email_id:
                email = data_dir / "emails" / f"{brk.email_id}.txt"
                brk.counterparty_message = email.read_text() if email.exists() else None
            # Account numbers are masked at the edge: the API never serves them in clear.
            brk.our_value, brk.their_value = redact(brk.our_value), redact(brk.their_value)
            breaks.append(brk)
        return cls(breaks)

    def list(self) -> list[Break]:
        return list(self._items.values())

    def get(self, break_id: str) -> Break:
        if break_id not in self._items:
            raise BreakNotFoundError(break_id)
        return self._items[break_id]

    def set_status(self, break_id: str, status: BreakStatus) -> None:
        self._items[break_id] = self.get(break_id).model_copy(update={"status": status})


class BreakService:
    def __init__(self, repository: BreakRepository, deps: AgentDeps) -> None:
        self._repo = repository
        self._graph: CompiledStateGraph = build_graph(deps)
        self._threads: dict[str, str] = {}  # break_id -> current LangGraph thread id

    def list(self) -> list[Break]:
        return self._repo.list()

    def get(self, break_id: str) -> Break:
        return self._repo.get(break_id)

    def triage(self, break_id: str) -> CaseView:
        """Run the agent until it pauses for approval, escalates or finishes."""
        brk = self._repo.get(break_id)
        thread_id = f"{break_id}-{uuid4().hex[:8]}"
        self._threads[break_id] = thread_id
        self._graph.invoke({"break_record": brk.model_dump(mode="json")}, self._config(thread_id))
        return self._case(break_id)

    def decide(self, break_id: str, decision: ApprovalDecision) -> CaseView:
        """Resume a paused run with the analyst's decision."""
        self._repo.get(break_id)
        thread_id = self._threads.get(break_id)
        if (
            thread_id is None
            or "approve" not in self._graph.get_state(self._config(thread_id)).next
        ):
            raise NotAwaitingApprovalError(break_id)
        self._graph.invoke(
            Command(resume=decision.model_dump(mode="json")), self._config(thread_id)
        )
        return self._case(break_id)

    def case(self, break_id: str) -> CaseView:
        self._repo.get(break_id)
        return self._case(break_id)

    def _case(self, break_id: str) -> CaseView:
        brk = self._repo.get(break_id)
        thread_id = self._threads.get(break_id)
        if thread_id is None:
            return CaseView(break_record=brk, status=brk.status)
        values = self._graph.get_state(self._config(thread_id)).values
        status = BreakStatus(values.get("status", BreakStatus.NEW))
        self._repo.set_status(break_id, status)
        return CaseView(
            break_record=values.get("break_record", brk.model_dump()),
            status=status,
            triage=values.get("triage"),
            citations=values.get("citations", []),
            lookups=values.get("lookups", {}),
            proposal=values.get("proposal"),
            decision=values.get("decision"),
            escalation_reason=values.get("escalation_reason"),
            risk_flags=values.get("risk_flags", []),
            tool_calls=values.get("tool_calls", []),
            steps=values.get("steps", 0),
        )

    @staticmethod
    def _config(thread_id: str) -> dict[str, Any]:
        return {"configurable": {"thread_id": thread_id}}


_service: BreakService | None = None


def get_break_service() -> BreakService:
    """FastAPI dependency. Override in tests via `app.dependency_overrides`."""
    global _service
    if _service is None:
        settings = get_settings()
        _service = BreakService(
            BreakRepository.from_data_dir(settings.data_dir), AgentDeps.from_settings(settings)
        )
    return _service
