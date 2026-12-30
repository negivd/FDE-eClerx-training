from sdc.mcp_servers.trade_lookup.server import build_server

if __name__ == "__main__":
    build_server().run("stdio")
