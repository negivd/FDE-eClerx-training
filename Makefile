.PHONY: install dev-backend dev-frontend lint format test check

install:
	cd backend && uv sync
	cd frontend && npm install

dev-backend:
	cd backend && uv run kyc-backend

dev-frontend:
	cd frontend && npm run dev

lint:
	cd backend && uv run ruff check . && uv run ruff format --check .
	cd frontend && npm run lint && npm run typecheck

format:
	cd backend && uv run ruff format . && uv run ruff check --fix .

test:
	cd backend && uv run pytest
	cd frontend && npm test

check: lint test
