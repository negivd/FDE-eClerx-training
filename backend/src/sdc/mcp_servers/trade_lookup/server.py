"""Read-only MCP server: `get_trade` (Increment 2.7).

Run over stdio:  uv run python -m sdc.mcp_servers.trade_lookup
TODO(Increment 3.2): deploy as a Lambda behind AgentCore Gateway.
"""

from typing import Any

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

from sdc.config import get_settings
from sdc.tools import LookupTools

DESCRIPTION = (
    "Look up a booked trade in trade capture by trade id, for example 'T-1001'. Read-only. "
    "Returns trade date, settle date, ISIN, instrument, side, quantity, price, currency, "
    "counterparty id and account id, or null if the trade id is unknown."
)


READ_ONLY = ToolAnnotations(read_only_hint=True, idempotent_hint=True)


def build_server(tools: LookupTools | None = None) -> MCPServer:
    lookup = tools or LookupTools.from_data_dir(get_settings().data_dir)
    mcp = MCPServer("trade-lookup")

    @mcp.tool(name="get_trade", description=DESCRIPTION, annotations=READ_ONLY)
    def get_trade(trade_id: str) -> dict[str, Any] | None:
        return lookup.get_trade(trade_id)

    return mcp
