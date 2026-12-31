# Settlement Desk Copilot (SDC)

The evolving project of the Hatchtra FDE Capability Program (Technology Track). It is a multi-step AI copilot that helps settlement analysts at **Northbridge Securities** (fictional) clear trade breaks faster, without adding risk. The copilot triages a break, grounds its answer in the SOPs, looks up trade and SSI data through read-only tools, and drafts a resolution. **A human approves every outbound message and every write.**

Brief: [Evolving_Project_Settlement_Desk_Copilot.pdf](Evolving_Project_Settlement_Desk_Copilot.pdf). Docs: [docs/](docs/). Team process and role logs: [team/](team/).

## Team G4 and Sprint 1 roles

Full charter: [team/charter.md](team/charter.md). Sprint 1 status: [team/sprint-01/review.md](team/sprint-01/review.md).

| ID | Member | Sprint 1 role | Sprint 1 |
|----|--------|---------------|----------|
| M1 | Vishwadeep Negi (TL 1) | 1 · Client Lead | Active |
| M2 | Tejas Gangole | 2 · Solution Architect | Not available |
| M3 | Kalpana Nirmalkar | 4 · Platform and DevOps | Not available |
| M4 | Prashant Tat | 5 · Trust and Eval | Not available |
| M5 | Rutuja Ananda Phapale | To be allocated | Not available |
| M6 | Rajiv Verma | To be allocated | Not available |
| M7 | Saurav Sanjeev Patil (new addition) | To be allocated | Not available |
| M8 | Harshal Joshi (TL 2) | To be allocated | Not available |
| M9 | Deepak Dhage (TL 1) | To be allocated | Not available |

> **Note:** team members were **not available in Sprint 1**. The role mapping above records ownership, but **Vishwadeep Negi (M1) did all Sprint 1 activity**, including the unassigned AI Builder role (3). Each Sprint 1 document names the role that owns it and says it was prepared by M1.

- **Pilot slice:** SSI mismatch and missing or wrong allocation breaks first (48–55% of volume). The copilot does read-only lookups, cites the SOP section and drafts a correction or counterparty message. **An analyst approves every outbound message and every batch line.** The other four break types get classification and the cited SOP only.
- **Problem statement:** [docs/01-discovery/06-problem-statement.md](docs/01-discovery/06-problem-statement.md), v1. **Confirmation date: pending** (awaiting the client role-player).

## GitHub repository

| Item | Value |
|------|-------|
| URL | https://github.com/negivd/FDE-eClerx-training |
| Owner | `negivd` (Vishwadeep Negi) |
| Clone | `git clone https://github.com/negivd/FDE-eClerx-training.git` |
| Default branch | `main`. CI ([.github/workflows/ci.yml](.github/workflows/ci.yml)) runs on every push to `main` and on every PR |
| Branches | One branch per increment or sprint package, e.g. `sprint-01-deliverables`, `inc-2.1-triage-call` |
| PRs | Use the [PR template](.github/pull_request_template.md). The reviewer must hold a **different role** from the author. Disclose AI assistance |
| Collaborators | Team members must be added under *Settings → Collaborators → Add people* and accept the email invite before they can be requested as reviewers. On GitHub, a PR author cannot approve their own PR |

| Part | Stack | Tooling |
|------|-------|---------|
| [backend/](backend/) | Python 3.12, FastAPI, LangGraph, MCP, boto3 (Bedrock) | uv, ruff, pytest |
| [frontend/](frontend/) | React 19, TypeScript, Vite: the analyst ops console | Vitest, Testing Library, oxlint |
| [evals/](evals/) | Golden sets and the offline eval runner | `make eval` |
| [infra/](infra/) | CDK or Terraform (decision in Sprint 3/4) | |

## Layout

The brief's engineering conventions (section 4) map onto this repo as follows:

| Brief | This repo |
|-------|-----------|
| `docs/01-discovery … 07-runbook` | [docs/](docs/) (unchanged) |
| `data/` | [data/](data/); a tiny invented sample is in [data/sample/](data/sample/) |
| `src/sdc/agent/` (graph, state, nodes) | [backend/src/sdc/agent/](backend/src/sdc/agent/) |
| `src/sdc/rag/` (ingest, retriever) | [backend/src/sdc/rag/](backend/src/sdc/rag/) |
| `src/sdc/mcp_servers/` (trade_lookup, ssi_lookup) | [backend/src/sdc/mcp_servers/](backend/src/sdc/mcp_servers/) |
| `src/sdc/integrations/settlement_batch.py` | [backend/src/sdc/integrations/](backend/src/sdc/integrations/) |
| `src/sdc/guardrails/`, `observability/` | [backend/src/sdc/guardrails/](backend/src/sdc/guardrails/), [backend/src/sdc/observability/](backend/src/sdc/observability/) |
| *(not in brief)* API + ops console | [backend/src/sdc/api/](backend/src/sdc/api/), [frontend/](frontend/) |
| `tests/` | [backend/tests/](backend/tests/) (pytest) and co-located `frontend/src/**/*.test.tsx` (Vitest) |
| `infra/`, `evals/`, `.github/workflows/` | same names at the repo root |

The module map and safety invariants are in [backend/src/sdc/README.md](backend/src/sdc/README.md).

## How a break flows

```mermaid
flowchart LR
  intake --> classify
  classify -->|injection / unknown / human-only / low confidence| escalate
  classify --> extract --> retrieve_sop --> lookup
  lookup -->|trade or SSI missing| escalate
  lookup --> propose --> approve{{"approve (human interrupt)"}}
  approve -->|approve / edit| act --> log
  approve -->|reject| log
  escalate --> log
```

## Getting started

```bash
make install        # uv sync + npm install
make dev-backend    # http://127.0.0.1:8000  (API docs at /docs)
make dev-frontend   # http://localhost:5173  (proxies /api to the backend)
```

By default everything runs **offline** (`SDC_USE_MOCKS=true`): `FakeLLM`, a local SOP retriever and in-process mocks over `data/sample/`. To use Bedrock, set `SDC_USE_MOCKS=false`, `SDC_BEDROCK_MODEL_ID` and `SDC_KNOWLEDGE_BASE_ID` in `backend/.env`. AWS credentials come from the SageMaker role or your AWS profile, never from files in this repo.

API at a glance: `GET /api/breaks`, `GET /api/breaks/{id}/case`, `POST /api/breaks/{id}/triage`, `POST /api/breaks/{id}/decision` with `{"action": "approve" | "edit" | "reject", "edited_body": "..."}`.

## Quality checks

```bash
make lint      # ruff check/format --check (backend + evals), oxlint, tsc
make format    # ruff format + autofix
make test      # pytest + vitest
make eval      # offline evals over evals/golden_set.jsonl
make check     # all of the above
```

Backend directly: `cd backend && uv run pytest`, `uv add <pkg>`, `uv add --dev <pkg>`.
Frontend directly: `cd frontend && npm test`, `npm run test:watch`, `npm run coverage`.

## Building an increment

1. Find the increment in the brief and its `TODO(Increment X.Y)` marker in the code (`grep -rn "TODO(Increment" backend`).
2. Change the backend module, add or extend the tests in `backend/tests/` that mirror it, and keep `FakeLLM` and the mocks working so CI stays offline.
3. If the API shape changes, mirror it in `frontend/src/api/types.ts` and add co-located component tests.
4. Write or update the doc in `docs/` and the role log in `team/sprint-NN/role-logs/`.
5. Open a small PR, one per increment, using the [PR template](.github/pull_request_template.md).

## Rules from the brief

- Every merge is reviewed by someone **in a different role**.
- Disclose AI-assisted commits in the PR description. The author must be able to explain every line.
- No real client data, no secrets, no model keys in the repo, notebooks or logs.
- From Sprint 4, every PR that changes prompts or retrieval runs the offline eval before merging (the `evals` CI job becomes blocking).
