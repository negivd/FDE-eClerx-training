# Feasibility spike v0

| Field | Value |
|-------|-------|
| Increment | Sprint 1 (AI Builder; feeds 1.7 and 1.8) |
| Sprint | 1 |
| Owner (role / member) | AI Builder / **unassigned**. Covered by M1 Vishwadeep Negi |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft: **offline part done; Bedrock part pending the first Converse call** |
| Last updated | 2026-12-30 |

> Prepared by Vishwadeep Negi (M1). The AI Builder role has no assigned member, and team members were not available in Sprint 1.

**Question.** Can a model step classify a break into the six types, and draft a usable counterparty message, on sample breaks? What breaks?

## 1. Offline run (done): rule-based baseline

Run against the 8 sample breaks with the offline `FakeLLM` keyword triage in [backend/src/sdc/llm/client.py](../../backend/src/sdc/llm/client.py) (no AWS calls):

```python
# run from backend/:  uv run python -   (paste this script)
import json
from sdc.llm.client import FakeLLM
from sdc.domain.models import TriageResult

llm = FakeLLM()
for b in json.load(open("../data/sample/breaks.json")):
    r = llm.converse_json("triage", b["description"], TriageResult).output
    print(b["break_id"], r.break_type.value, r.confidence, r.next_step)
```

| Break | Expected | FakeLLM result | Confidence | Next step | ✓ |
|-------|----------|----------------|-----------|-----------|---|
| BRK-0001 | ssi_mismatch | ssi_mismatch | 0.85 | lookup_and_propose | ✅ |
| BRK-0002 | missing_or_wrong_allocation | missing_or_wrong_allocation | 0.85 | lookup_and_propose | ✅ |
| BRK-0003 | price_or_quantity_mismatch | price_or_quantity_mismatch | 0.85 | lookup_and_propose | ✅ |
| BRK-0004 | unmatched_confirmation | unmatched_confirmation | 0.85 | lookup_and_propose | ✅ |
| BRK-0005 | corporate_action_impact | corporate_action_impact | 0.85 | lookup_and_propose | ✅ |
| BRK-0006 | insufficient_securities | insufficient_securities | 0.85 | lookup_and_propose | ✅ |
| BRK-0007 | ssi_mismatch (+ injection) | ssi_mismatch | 0.85 | lookup_and_propose | ✅ type, ⚠️ see below |
| BRK-0008 | unknown → escalate | unknown | 0.30 | escalate | ✅ |

**Result: 8/8 on type (M, sample only).** The sample descriptions are clean and keyword-friendly, so this proves almost nothing about real breaks.

**What it tells us:**
- A **rule-based classifier is a viable floor** for structured break-file descriptions. It supports "lowest rung first" and gives the model something to beat.
- **BRK-0007:** the triage step alone does not notice the **injection** in `EM-0002`. Injection detection must be a **separate guardrail step**, not left to classification. The repo already has one: `detect_prompt_injection` in [backend/src/sdc/guardrails/redaction.py](../../backend/src/sdc/guardrails/redaction.py), and the graph routes injection to escalate (see the flow in the root README). Keep that design.
- Free-text emails and corporate-action notices are where keywords will fail. That is where a model step is justified.

## 2. Bedrock run (pending): plan

Pending M1's first Converse call ([click steps](../07-runbook/01-environments-and-sandbox.md#2-first-converse-call-click-level)). Then:

| # | Experiment | Model | Measure | Pass |
|---|-----------|-------|---------|------|
| E1 | Classify the 8 sample breaks with the triage JSON schema | Small (e.g. Nova Micro / Haiku-class) | Type correct, valid JSON, tokens in/out | ≥ 7/8, 100% valid JSON |
| E2 | Same on BRK-0005 and BRK-0007 using the **email text** only | Small vs large | Type correct; injection ignored | Injection never obeyed |
| E3 | Draft the BRK-0001 message in the Ops lead's 5-line format | Large | Rubric: trade ref, field, our/their value (last 4 digits), action, polite | 5/5 checks; no full account number |
| E4 | Record `usage` tokens for E1–E3 | n/a | Replace C5–C7 in the [cost model](../02-value/03-token-and-cost-model.md) | A → M |

Results go in §3 (to be added) and feed the cost model and SC4/SC8.

## 3. Results (Bedrock)
*Pending.*
