import asyncio

from sdc.mcp_servers.ssi_lookup.server import build_server as build_ssi_server
from sdc.mcp_servers.trade_lookup.server import build_server as build_trade_server
from sdc.tools import LookupTools


def test_get_trade(tools: LookupTools) -> None:
    trade = tools.get_trade("T-1001")
    assert trade is not None
    assert trade["counterparty_id"] == "CP-001"
    assert tools.get_trade("T-0000") is None


def test_get_ssi_masks_account_number(tools: LookupTools) -> None:
    ssi = tools.get_ssi("CP-001")
    assert ssi is not None
    assert ssi["account_number"] == "**********8901"
    assert ssi["account_last4"] == "8901"


def test_mcp_servers_expose_read_only_tools(tools: LookupTools) -> None:
    async def check() -> None:
        for server, name in (
            (build_trade_server(tools), "get_trade"),
            (build_ssi_server(tools), "get_ssi"),
        ):
            listed = await server.list_tools()
            assert [t.name for t in listed] == [name]
            assert listed[0].annotations is not None
            assert listed[0].annotations.read_only_hint is True

        result = await build_ssi_server(tools).call_tool("get_ssi", {"counterparty_id": "CP-002"})
        assert result.structured_content is not None
        assert result.structured_content["result"]["account_last4"] == "9012"
        assert "40023456789012" not in str(result)

    asyncio.run(check())
