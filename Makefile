.PHONY: install dev-backend dev-frontend mcp-trade mcp-ssi lint format test eval check

install:
	cd backend && uv sync
	cd frontend && npm install

dev-backend:
	cd backend && uv run sdc-api

dev-frontend:
	cd frontend && npm run dev

mcp-trade:
	cd backend && uv run python -m sdc.mcp_servers.trade_lookup

mcp-ssi:
	cd backend && uv run python -m sdc.mcp_servers.ssi_lookup

lint:
	cd backend && uv run ruff check . ../evals && uv run ruff format --check . ../evals
	cd frontend && npm run lint && npm run typecheck

format:
	cd backend && uv run ruff format . ../evals && uv run ruff check --fix . ../evals

test:
	cd backend && uv run pytest
	cd frontend && npm test

eval:
	uv run --project backend python evals/run_evals.py

check: lint test eval
