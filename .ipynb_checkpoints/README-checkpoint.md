# NewkycProject

KYC (Know Your Customer) application.

| Part | Stack | Tooling |
|------|-------|---------|
| `backend/` | Python 3.12, FastAPI, Pydantic | uv, ruff, pytest |
| `frontend/` | React 19, TypeScript, Vite | Vitest, Testing Library, oxlint |

## Layout

```
backend/
  src/kyc_backend/
    main.py              # FastAPI app factory, CORS, router registration
    config.py            # Settings from env vars (KYC_*) / .env
    api/routes/          # HTTP layer: one module per resource
    models/              # Pydantic domain models
    services/            # Business logic + repositories (in-memory for now)
  tests/                 # pytest; conftest.py provides an isolated TestClient
frontend/
  src/
    api/                 # fetch client + shared TS types (mirror backend models)
    components/          # UI components, tests live next to them (*.test.tsx)
    test/setup.ts        # Vitest + jest-dom setup
```

## Getting started

```bash
make install        # uv sync + npm install
make dev-backend    # http://127.0.0.1:8000  (API docs at /docs)
make dev-frontend   # http://localhost:5173  (proxies /api to the backend)
```

## Quality checks

```bash
make lint      # ruff check/format --check, oxlint, tsc
make format    # ruff format + autofix
make test      # pytest + vitest
make check     # all of the above
```

Backend directly: `cd backend && uv run pytest`, `uv add <pkg>`, `uv add --dev <pkg>`.
Frontend directly: `cd frontend && npm test`, `npm run test:watch`, `npm run coverage`.

## Adding a feature

1. Add a model in `backend/src/kyc_backend/models/`.
2. Add a service in `services/` and a router in `api/routes/`, then register it in `main.py`.
3. Add tests in `backend/tests/`.
4. Mirror the types in `frontend/src/api/types.ts`, add client calls, build components with co-located tests.
