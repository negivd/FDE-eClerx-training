# 03 · Options

Compare the solution options and recommend one. Not every break type needs an agent: "when we would choose differently" is part of the answer.

**Sprint 1 (Days 4–5)** · **Owner:** Solution Architect · **Contributors:** AI Builder (feasibility spike) · **Reviewer:** a different role

## The three options to compare

| Option | What it is | What to test |
|--------|-----------|--------------|
| A. Knowledge-base copilot | Bedrock Knowledge Base Q&A for analysts. Assistive, takes no actions. | Cheapest and safest. Does it move the success criteria enough? |
| B. Deterministic workflow | Step Functions or Bedrock Flows with LLM steps for classification and drafting | Predictable and auditable. How well does it handle messy breaks? |
| C. Agent with approval gate | LangGraph agent on AgentCore using tools, with a human approving actions | Most flexible. Cost, control and security burden. |

## Documents expected

| File | Increment | Contents |
|------|-----------|----------|
| `01-solution-spectrum-scan.md` | Sprint 1 | Rule, RPA, workflow, RAG and agent mapped against the six break types |
| `02-feasibility-spike.md` | Sprint 1 | Bedrock playground and Converse API experiments on sample breaks: what worked and what didn't |
| `03-options-tradeoff-matrix.md` | 1.8 | The three options scored on fit, cost, feasibility, adoption and security. A preferred option, plus "when we would choose differently". |

The recommendation is recorded as `ADR-001-solution-option.md` in [04-architecture](../04-architecture/).

## Done when (Sprint 1 exit gate)
- The options matrix with cost and value rationale is complete, and a preferred option is recommended.
