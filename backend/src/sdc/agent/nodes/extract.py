"""Extract: pull structured fields from the break and any counterparty document.

TODO(Increment 2.x): extract fields from confirmation PDFs and emails with Textract or
a Bedrock call, and report missing fields back into triage.
"""

from typing import Any

from sdc.agent.deps import AgentDeps
from sdc.agent.state import SDCState
from sdc.domain.models import Break


def run(state: SDCState, deps: AgentDeps) -> dict[str, Any]:
    brk = Break.model_validate(state["break_record"])
    extracted = {"field": brk.field, "our_value": brk.our_value, "their_value": brk.their_value}
    extracted["missing"] = [k for k, v in extracted.items() if not v]
    return {"extracted": extracted}
