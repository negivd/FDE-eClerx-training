# backend/ (sdc-backend)

Python 3.12 uv project for the Settlement Desk Copilot: FastAPI API, LangGraph agent, MCP servers and integrations. The package is in [src/sdc/](src/sdc/). See the [root README](../README.md) for setup.

```bash
uv sync                                   # create .venv from uv.lock
uv run sdc-api                            # API on http://127.0.0.1:8000 (docs at /docs)
uv run pytest                             # tests
uv run ruff check . && uv run ruff format --check .
uv run python -m sdc.mcp_servers.trade_lookup    # MCP server over stdio
uv add <pkg> / uv add --dev <pkg>         # dependencies
```

Settings are `SDC_*` env vars (see [.env.example](.env.example)). `SDC_USE_MOCKS=true` (the default) runs fully offline. Set it to `false` and configure `SDC_BEDROCK_MODEL_ID` and `SDC_KNOWLEDGE_BASE_ID` to use Bedrock.
