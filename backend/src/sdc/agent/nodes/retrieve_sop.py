"""Retrieve SOP: cited retrieval over the Ops wiki SOPs (Increments 2.3, 2.4)."""

from typing import Any

from sdc.agent.deps import AgentDeps
from sdc.agent.state import SDCState
from sdc.domain.models import Break


def run(state: SDCState, deps: AgentDeps) -> dict[str, Any]:
    brk = Break.model_validate(state["break_record"])
    break_type = state["triage"]["break_type"].replace("_", " ")
    citations = deps.retriever.retrieve(f"{break_type} {brk.description}", k=3)
    return {"citations": [c.model_dump(mode="json") for c in citations]}
