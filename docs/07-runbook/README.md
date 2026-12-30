# 07 · Runbook

How to deploy, observe and operate the copilot, so that a stranger can deploy it and an on-call engineer can support it.

**Sprint 1 (sandbox), Sprint 3 (deploy), Sprint 4 (main)** · **Owner:** Platform and DevOps · **Contributors:** Solution Architect (runbook structure, support model) · **Reviewer:** a different role

## Documents expected

| File | Increment | Contents |
|------|-----------|----------|
| `01-environments-and-sandbox.md` | 1.0 | Sandbox setup, repo, budgets and cost alarms, how to make the first Converse call |
| `02-deployment-guide.md` | 3.1–3.3 | Deploying to AgentCore Runtime, API Gateway, Step Functions and SQS, step by step |
| `03-observability.md` | 4.3 | Langfuse tracing, a dashboard with cost per break and p95 latency, CloudWatch alarms |
| `04-ci-cd-and-iac.md` | 4.6 | CDK or Terraform stack. The pipeline runs tests and an offline eval gate, and a PR with failing evals is blocked. |
| `05-production-readiness-checklist.md` | 4.7 | Reliability, scaling, fallback model, support model and rollback, each marked pass, fail or n/a |
| `06-runbook.md` | 4.7 | Daily operations: start of day, monitoring, the end-of-day batch before the core cut-off, response-file reconciliation |
| `07-rollback-and-incidents.md` | 4.7 | Rolling back the agent, prompt, guardrail or KB version. Playbooks for DLQ backlog, throttling, empty retrieval, a missed cut-off and suspected prompt injection. |

## Done when (Sprint 4 exit gate)
- An observability dashboard and the production readiness checklist are complete.
