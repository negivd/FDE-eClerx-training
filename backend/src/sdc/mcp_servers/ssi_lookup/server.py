"""Read-only MCP server: `get_ssi` (Increment 2.7).

Run over stdio:  uv run python -m sdc.mcp_servers.ssi_lookup
SSI data is classified confidential: the tool never returns a full account number.
"""

from typing import Any

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

from sdc.config import get_settings
from sdc.tools import LookupTools

DESCRIPTION = (
    "Look up the reference standing settlement instructions (SSI) for a counterparty id, "
    "for example 'CP-001'. Read-only. Returns counterparty name, custodian, BIC, place of "
    "settlement and valid-from date. The account number is masked and only account_last4 "
    "is returned. Returns null if the counterparty is unknown."
)


READ_ONLY = ToolAnnotations(read_only_hint=True, idempotent_hint=True)


def build_server(tools: LookupTools | None = None) -> MCPServer:
    lookup = tools or LookupTools.from_data_dir(get_settings().data_dir)
    mcp = MCPServer("ssi-lookup")

    @mcp.tool(name="get_ssi", description=DESCRIPTION, annotations=READ_ONLY)
    def get_ssi(counterparty_id: str) -> dict[str, Any] | None:
        return lookup.get_ssi(counterparty_id)

    return mcp
