# infra/

Infrastructure as code: AWS CDK or Terraform. Record the choice in `docs/04-architecture/ADR-NNN-iac-tool.md`.

Covers the Knowledge Base, AgentCore Runtime and Gateway, API Gateway, Step Functions, EventBridge, SQS with a DLQ, Lambda tools, IAM roles (one per tool or agent, no wildcards), KMS, Secrets Manager, budgets and CloudWatch alarms.

Increments: 1.0 (budgets, sandbox), 2.3 (KB infra), 3.1–3.5 (deploy, identity), 4.6 (core stack in IaC). No secrets or account IDs are committed here.
