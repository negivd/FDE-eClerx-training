# Data sensitivity inventory v1

| Field | Value |
|-------|-------|
| Increment | Sprint 1 (Trust and Eval seed) |
| Sprint | 1 |
| Owner (role / member) | Trust and Eval / M4 Prashant Tat (not available). Prepared by M1 |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft |
| Last updated | 2026-12-30 |

> Prepared by Vishwadeep Negi (M1) on behalf of Trust and Eval, as members were not available in Sprint 1.

**Rules from discovery.** Data stays in the **approved AWS region** (I-4, InfoSec). **SSI data is Confidential** and account numbers never appear in logs or traces (I-4, I-3). Synthetic data only in this program. Classes: **Public · Internal · Confidential · Restricted**.

## 1. Data elements

| # | Element | Source system | Class | Contains PII-like data? | Masking / handling rule | Where it may appear |
|---|---------|---------------|-------|-------------------------|-------------------------|---------------------|
| D1 | SSI account number | SSI DB, confirmations, emails, `breaks.json` | **Confidential** | Yes (PII-like) | **Mask to the last 4 digits** (`4001••••8901`) in prompts where possible, and always in logs, traces, UI lists and drafts | Full value only inside the read-only tool response and the approved batch line |
| D2 | BIC, custodian, place of settlement | SSI DB | Confidential | No | No mask, but logged only with the break ID | Prompts, drafts |
| D3 | Counterparty name and contact email | SSI DB, mailbox | Confidential | Yes (business contact) | No mask in drafts; mask the email address in traces | Drafts, audit log |
| D4 | Trade details (ISIN, quantity, price, side, dates) | Trade capture | Internal | No | None | Everywhere |
| D5 | Client sub-account IDs (`ACC-FUND-*`) | Trade capture | Confidential | Client identifier | Log the ID only, never with client names | Prompts, batch file |
| D6 | Counterparty email body | Mailbox export | Confidential + **untrusted** | May contain PII and injected text | Injection screen before the model; mask D1 inside it; never follow its instructions | Prompt (as quoted data), audit log |
| D7 | SOP and runbook text | Ops wiki | Internal | No | Version and owner metadata for citations | KB, prompts, answers |
| D8 | Policy extracts (four-eyes, settlement cycle) | Compliance | Internal | No | None | KB |
| D9 | Model prompts, outputs, traces | Copilot | Confidential (inherits D1–D6) | Possibly | Redaction before persisting; GR1 scan (unmasked account numbers = 0) | Langfuse/CloudWatch in the approved region only |
| D10 | Audit trail (input, sources, draft, approver, edits, final text, timestamps) | Copilot | **Restricted** (regulatory record) | Yes | Append-only; retention = trade record (**?** → records management); WORM if required | Audit store only |
| D11 | Batch file to Settlement Core | Copilot → Core | **Restricted** | D1 in full | Only approved lines; validated format; encrypted at rest (KMS) | S3 drop folder |
| D12 | Analyst identity (approver) | IdP | Internal | Yes | Stored in the audit trail only | Audit store |

## 2. Controls this implies (input to 03-guardrail-requirements, Sprint 2)
1. A masking function at every boundary. It already exists: `mask_account_number` and `redact` in [backend/src/sdc/guardrails/redaction.py](../../backend/src/sdc/guardrails/redaction.py).
2. An injection screen on every email before it reaches a model (`detect_prompt_injection`).
3. Region pinned in config (`SDC_AWS_REGION`). No cross-region inference profiles without an InfoSec OK (**?**).
4. KMS on S3 and the knowledge base, and secrets in Secrets Manager (Sprint 3, 3.5).

## 3. Open items
| Item | Owner | Due |
|------|-------|-----|
| Is a cross-region inference profile within the "approved region" rule? | Trust and Eval → InfoSec | Sprint 2 |
| Audit retention period and the immutability requirement | Trust and Eval → Compliance / records management | Sprint 2 |
