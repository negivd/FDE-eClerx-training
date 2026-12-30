"""Lookup: read-only tool calls to trade capture and the SSI database (Increments 2.2, 2.7).

TODO(Increment 2.7): call the tools through the MCP servers instead of in-process.
"""

from typing import Any

from sdc.agent.deps import AgentDeps
from sdc.agent.state import SDCState
from sdc.domain.models import Break, BreakType


def run(state: SDCState, deps: AgentDeps) -> dict[str, Any]:
    brk = Break.model_validate(state["break_record"])
    break_type = BreakType(state["triage"]["break_type"])
    tool_calls = ["get_trade"]
    trade = deps.tools.get_trade(brk.trade_id)
    lookups: dict[str, Any] = {"trade": trade, "checks": {}}

    if trade is None:
        return {
            "lookups": lookups,
            "tool_calls": tool_calls,
            "escalation_reason": f"trade {brk.trade_id} not found in trade capture",
        }

    if break_type is BreakType.SSI_MISMATCH:
        tool_calls.append("get_ssi")
        ssi = deps.tools.get_ssi(brk.counterparty_id)
        lookups["ssi"] = ssi
        if ssi is None:
            return {
                "lookups": lookups,
                "tool_calls": tool_calls,
                "escalation_reason": f"no SSI reference record for {brk.counterparty_id}",
            }
        lookups["checks"] = {
            "our_value_matches_reference": brk.our_value[-4:] == ssi["account_last4"],
            "their_value_matches_reference": brk.their_value[-4:] == ssi["account_last4"],
        }

    return {"lookups": lookups, "tool_calls": tool_calls}
