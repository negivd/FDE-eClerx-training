# Environments and sandbox (Increment 1.0)

| Field | Value |
|-------|-------|
| Increment | 1.0 |
| Sprint | 1 |
| Owner (role / member) | Platform and DevOps / M3 Kalpana Nirmalkar (not available). Prepared by M1 |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft: **first Converse calls done 2026-12-31 (§2.4); budget alarm pending** |
| Last updated | 2026-12-31 |

> Prepared by Vishwadeep Negi (M1) on behalf of Platform and DevOps, as members were not available in Sprint 1.

## 1. Sandbox readiness checklist (Day 3, Lab 3)

| Check | How | Pass condition | Status (2026-12-30) |
|-------|-----|----------------|---------------------|
| Login | Open the team AWS sandbox account | Every member is in | ⚠️ **M1 only.** Other members not available in Sprint 1 |
| Browser IDE | SageMaker Studio → Code Editor | Opens and runs Python | ✅ M1 (SageMaker Studio, execution role `getlabs-fde-sagemaker-exec`) |
| Model access | First Converse call (§2) | A reply and token counts | ✅ M1, 2026-12-31: 6 calls (Haiku 4.5 + Sonnet 4.5) from Code Editor, evidence in §2.4 |
| Repo | From the template; README lists the roles | Created, roles listed | ✅ https://github.com/negivd/FDE-eClerx-training; roles in the [README](../../README.md#team-g4-and-sprint-1-roles) |
| Secrets | Search the repo for keys | None found | ✅ Scan for `AKIA…`, `aws_secret_access_key`, private keys found nothing; `.env` is git-ignored (2026-12-30) |
| Coding tool | Open the assigned AI tool in the IDE | Works in the IDE | ✅ Claude Code in SageMaker Studio Code Editor (M1) |

Log any failure here with the exact error text, for eClerx IT.

## 2. First Converse call (click level)

You can do this in the Bedrock console (2.1) **or** in Code Editor (2.2). Both count. Do 2.2 if you can, because it proves the IDE can reach Bedrock and shows the token counts that the cost model needs.

### 2.1 Bedrock console playground (no code)
1. In SageMaker Studio, open the **AWS console** from the sandbox launcher (or https://console.aws.amazon.com/ with the sandbox login).
2. Top-right region selector → choose **US East (N. Virginia) us-east-1** (the team's approved region; see `SDC_AWS_REGION`).
3. Search bar → type **Bedrock** → open **Amazon Bedrock**.
4. Left menu → **Model access** (or **Bedrock configurations → Model access**). Check that the model you want shows **Access granted**. Good small choices: **Amazon Nova Micro**, or an **Anthropic Claude Haiku**-class model. If it isn't granted, tell the facilitator. Don't request access yourself unless the sandbox allows it.
5. Left menu → **Playgrounds → Chat / Text** → **Select model** → pick the provider and model → **Apply**.
6. Type: `In one line: what is a trade break?` → **Run**.
7. Under the reply, open the **model metrics** panel (the ⓘ / "Metrics" toggle). Note the **input tokens**, **output tokens** and **latency**.
8. Take a screenshot and copy the numbers into §2.4.

### 2.2 Code Editor terminal (recommended; matches the Day 2 slide)
1. In SageMaker Studio → **Code Editor** → open the space → **Open**.
2. Menu **Terminal → New Terminal**.
3. Find a model ID enabled in your region:
   ```bash
   aws bedrock list-foundation-models --region us-east-1 \
     --query "modelSummaries[?contains(inferenceTypesSupported,'ON_DEMAND')].modelId" --output text | tr '\t' '\n' | head -30
   ```
   Pick one, e.g. `amazon.nova-micro-v1:0`. If a model shows only `INFERENCE_PROFILE` (many Claude models do), list the profiles and use the `us.`-prefixed ID:
   ```bash
   aws bedrock list-inference-profiles --region us-east-1 --query "inferenceProfileSummaries[].inferenceProfileId" --output text | tr '\t' '\n'
   ```
   *(Ask InfoSec whether cross-region profiles fit the "approved region" rule. See the [data sensitivity inventory](../05-security/01-data-sensitivity-inventory.md).)*
4. Create the script **outside the repo**, so nothing lands in git:
   ```bash
   mkdir -p ~/scratch && cat > ~/scratch/first_converse.py <<'EOF'
   import boto3

   REGION = "us-east-1"
   MODEL_ID = "amazon.nova-micro-v1:0"   # replace with the ID from step 3
   PROMPT = "In one line: what is a trade break?"

   client = boto3.client("bedrock-runtime", region_name=REGION)
   reply = client.converse(
       modelId=MODEL_ID,
       messages=[{"role": "user", "content": [{"text": PROMPT}]}],
       inferenceConfig={"maxTokens": 100, "temperature": 0},
   )
   print(reply["output"]["message"]["content"][0]["text"])
   print(reply["usage"])          # inputTokens, outputTokens, totalTokens
   print(reply["metrics"])        # latencyMs
   EOF
   ```
5. Run it with the project's Python (boto3 is already installed there):
   ```bash
   cd ~/G4-FDE-Project/backend && uv run python ~/scratch/first_converse.py
   ```
   No keys are needed: the SageMaker execution role signs the call.
6. If you see `AccessDeniedException`, the model isn't enabled for the role. If you see `ValidationException ... on-demand throughput isn't supported`, use the inference-profile ID from step 3.
7. Copy the reply, the `usage` line and the `latencyMs` into §2.4. **Don't paste any account IDs or ARNs.**
8. Optional, to tie it to the app: set `SDC_USE_MOCKS=false` and `SDC_BEDROCK_MODEL_ID=<id>` in `backend/.env` (git-ignored) and run `make dev-backend`.

### 2.3 Measure three sample breaks (feeds the cost model, AI Builder)
After 2.2 works, change `PROMPT` to the `description` of BRK-0001, BRK-0002 and BRK-0007 from `data/sample/breaks.json`, with the instruction "Classify into one of: ssi_mismatch, missing_or_wrong_allocation, price_or_quantity_mismatch, unmatched_confirmation, corporate_action_impact, insufficient_securities, unknown. Reply with JSON {break_type, confidence}." Record the tokens in the [feasibility spike](../03-options/02-feasibility-spike.md) (E1, E4) and update C5 in the [cost model](../02-value/03-token-and-cost-model.md).

### 2.4 Evidence (fill in)
| Member | Date | Method (console / IDE) | Model ID | Reply (first line) | Input tokens | Output tokens | Latency ms |
|--------|------|------------------------|----------|--------------------|--------------|---------------|------------|
| M1 Vishwadeep Negi | 2026-12-31 | IDE (Code Editor, `BedrockConverseClient`) | `us.anthropic.claude-haiku-4-5-20251001-v1:0` | BRK-0001 → `ssi_mismatch`, confidence 0.95 | 469 | 175 | 1,379 |
| M1 Vishwadeep Negi | 2026-12-31 | IDE | `us.anthropic.claude-haiku-4-5-20251001-v1:0` | BRK-0003 → `price_or_quantity_mismatch`, 0.95 | 463 | 207 | 1,633 |
| M1 Vishwadeep Negi | 2026-12-31 | IDE | `us.anthropic.claude-haiku-4-5-20251001-v1:0` | BRK-0007 → `ssi_mismatch`, 0.95; "Do not process the account change via email" | 581 | 213 | 2,041 |
| M1 Vishwadeep Negi | 2026-12-31 | IDE | `us.anthropic.claude-sonnet-4-5-20250929-v1:0` | BRK-0001 draft: "T-1001 SSI Confirmation Required" | 593 | 263 | 3,866 |
| M1 Vishwadeep Negi | 2026-12-31 | IDE | `us.anthropic.claude-sonnet-4-5-20250929-v1:0` | BRK-0003 draft: "T-1004 – Price Discrepancy Requiring Confirmation" | 604 | 300 | 4,476 |
| M1 Vishwadeep Negi | 2026-12-31 | IDE | `us.anthropic.claude-sonnet-4-5-20250929-v1:0` | BRK-0007 draft: SSI confirmation request | 597 | 245 | 3,996 |

**Model ID note.** `backend/.env.example` has `SDC_BEDROCK_MODEL_ID=anthropic.claude-sonnet-4-5`. On-demand calls need the **inference profile ID** `us.anthropic.claude-sonnet-4-5-20250929-v1:0`. Find it with `aws bedrock list-inference-profiles --region us-east-1`. Use the `us.*` profile, not `global.*`, to keep data in the US regions. Fix `.env.example` in Sprint 2 (2.1). All account numbers were masked with `redact()` before sending; no ARNs or account IDs are recorded here.

## 3. Budget and cost alarm (Platform and DevOps, Day 4 spend guardrails)

If the sandbox role can't create budgets, ask eClerx IT to do it and record who did.

1. Console → search **Budgets** → **Billing and Cost Management → Budgets → Create budget**.
2. **Use a template** → **Monthly cost budget**. Name: `g4-sdc-sandbox-monthly`. Amount: the facilitator's sandbox cap (placeholder: **$100**).
3. Email recipients: vishwadeep.negi01@eclerx.com (add the others when they join) → **Create budget**. The template alerts at 85% and 100% actual, and 100% forecast.
4. Optional: **CloudWatch → Alarms → Create alarm → Billing → EstimatedCharges** above $50 → SNS email. Billing metrics live in us-east-1.

**Tag plan** (for cost tracing): `project=sdc`, `team=g4`, `env=sandbox`, `owner=<member-id>`, `increment=<x.y>` on every resource (KB, S3, Lambda, Step Functions, AgentCore).

**Spend guardrails in code:** `SDC_MAX_AGENT_STEPS=12` (cap the loop), `maxTokens` on every call (cap the output), tokens logged per call (`log_event("llm.converse", …)` in [backend/src/sdc/llm/client.py](../../backend/src/sdc/llm/client.py)), and a weekly review of cost per break.

| Item | Status |
|------|--------|
| Budget created | ⏳ Pending (M1 / eClerx IT) |
| Billing alarm | ⏳ Pending |
| Tags applied | n/a until resources exist (Sprint 2) |
