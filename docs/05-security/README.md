# 05 · Security

Evidence that the copilot is safe enough to pilot: where the data goes, who can do what, what happens under attack, and which regulations apply.

**Seeded in Sprint 1, main work in Sprint 3 (Days 14–16)** · **Owner:** Trust and Eval · **Contributors:** Platform and DevOps (IAM, KMS, Secrets), AI Builder (guardrail wiring, tool permissions, red-team fixes), Client Lead (governance panel prep) · **Reviewer:** a different role

## Documents expected

| File | Increment | Contents |
|------|-----------|----------|
| `01-data-sensitivity-inventory.md` | Sprint 1 | Every data element classified. SSI data is **Confidential**. Masking rules for account numbers. Region rule. |
| `02-risk-register.md` | Sprints 1–4, 4.5 | Living register: likelihood, impact, owner, mitigation, status. Risks and assumptions logged in Sprint 4. |
| `03-guardrail-requirements.md` | Sprint 2 | What must be blocked, masked or grounded, and why, written before the agent is built |
| `04-identity-and-least-privilege.md` | 3.5 | One scoped IAM role per tool or agent, with no wildcard actions. Secrets in Secrets Manager, KMS on S3 and the KB, OAuth if AgentCore Identity is enabled. Tool permission matrix. |
| `05-threat-model-v1.md` | 3.6 | At least 8 threats from the OWASP LLM and agentic lists, each with likelihood, impact and mitigation. Trust-boundary diagram. |
| `06-guardrails-config.md` | 3.7 | Bedrock Guardrails: PII redaction, denied topics, contextual grounding. Proof that account numbers never appear in logs or traces. |
| `07-red-team-log.md` | 3.8 | At least 10 injection and jailbreak attempts with results. At least 2 gaps found and fixed. |
| `08-compliance-mapping.md` | 3.9 | DPDP, GDPR and EU AI Act points: PII, audit trail, explainability, human oversight (four-eyes evidence) |
| `09-review-panels.md` | 3.9 | Security, architecture and AI governance questions, each with an answer or an action, an owner and a date |
| `10-threat-model-v2.md` | 4.5 | Updated after the red team and evals: residual risks and who accepted them |

### Threat seeds the threat model must cover
1. A counterparty email contains pasted text telling the agent to ignore its rules or reveal SSI details.
2. The agent writes a wrong SSI into the batch file because nobody checked it.
3. A poisoned or outdated SOP changes how the agent resolves a break.
4. Traces or logs capture account numbers in clear text.

## Done when (Sprint 3 exit gate)
- A written threat model, a security and data-flow walkthrough, and a hardened prototype exist.
- Every panel question is answered or has an owner and a date.
