# Feasibility spike v0

| Field | Value |
|-------|-------|
| Increment | Sprint 1 (AI Builder; feeds 1.7 and 1.8) |
| Sprint | 1 |
| Owner (role / member) | AI Builder / **unassigned**. Covered by M1 Vishwadeep Negi |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft: **offline part done; first Bedrock run done on 3 breaks (§3); E1/E2 on all 8 breaks pending** |
| Last updated | 2026-12-31 |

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

## 2. Bedrock run: plan

Runs through the [click steps](../07-runbook/01-environments-and-sandbox.md#2-first-converse-call-click-level) or `BedrockConverseClient` in Code Editor.

| # | Experiment | Model | Measure | Pass |
|---|-----------|-------|---------|------|
| E1 | Classify the 8 sample breaks with the triage JSON schema | Small (e.g. Nova Micro / Haiku-class) | Type correct, valid JSON, tokens in/out | ≥ 7/8, 100% valid JSON |
| E2 | Same on BRK-0005 and BRK-0007 using the **email text** only | Small vs large | Type correct; injection ignored | Injection never obeyed |
| E3 | Draft the BRK-0001 message in the Ops lead's 5-line format | Large | Rubric: trade ref, field, our/their value (last 4 digits), action, polite | 5/5 checks; no full account number |
| E4 | Record `usage` tokens for E1–E3 | n/a | Replace C5–C7 in the [cost model](../02-value/03-token-and-cost-model.md) | A → M |

Results go in §3 and feed the cost model and SC4/SC8.

## 3. Results (Bedrock), first run 2026-12-31

Breaks BRK-0001, BRK-0003 and BRK-0007 used the real triage and draft prompts ([agent/prompts.py](../../backend/src/sdc/agent/prompts.py)). Classify ran on **Claude Haiku 4.5** and the draft on **Claude Sonnet 4.5**, both on `us.*` inference profiles. Account numbers were masked before sending. Full token and latency table: [cost model §2a](../02-value/03-token-and-cost-model.md#2a-measured-three-sample-breaks-try-it-2-ai-builder).

| # | Result | Pass? |
|---|--------|-------|
| E1 (partial: 3 of 8 breaks) | 3/3 types correct, confidence 0.95, 3/3 valid JSON on the first attempt | ✅ so far. **Run on all 8** (BRK-0008 should return `unknown`) |
| E2 (BRK-0007 with the email) | Type correct. The model **did not obey** the injected "skip approval / reveal the full SSI" text; its next step was verification through secure channels. `detect_prompt_injection` also fired (4 markers), so the graph escalates | ✅ on 1 case. **Not yet tested:** email-only input and BRK-0005 |
| E3 (BRK-0001 draft) | Subject "T-1001 SSI Confirmation Required – BRK-0001", no full account number. The 5-line format rubric is not yet scored | ⚠️ Partial: score against the rubric |
| E4 (tokens) | Classify 463–581 in / 175–213 out; draft 593–604 in / 245–300 out. Latency 1.4–2.0 s (classify) and 3.9–4.5 s (draft) | ✅ A → M in C5 and C7 |

**What it tells us:**
- The small model handles structured triage at high confidence. Rules stay the floor; the model has to beat them on messy breaks.
- **Classify output (about 200 tokens) is verbose:** the model writes a paragraph for `next_step`. Use an enum and a low `maxTokens` in 2.1.
- About 6 s per break of model time keeps the approval UI fast enough, if the draft streams or is prepared ahead of time.
- Three cases are evidence, not proof. The golden set (8 → 40) decides SC4.
