# backend/tests/

Unit and integration tests for `src/sdc/`, run with `uv run pytest`. Mirror the package layout, for example `tests/agent/test_graph.py` or `tests/mcp_servers/test_tools.py`.

- `conftest.py` provides offline fixtures (`deps` with `FakeLLM`, the local retriever, an in-memory outbox), a `service`, and an API `client` with the service injected.
- Tests use only the synthetic data in `../../data/sample/`. No test may call AWS. Stub boto3 clients as in `tests/llm/test_client.py`.
