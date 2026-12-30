# System inventory v1

| Field | Value |
|-------|-------|
| Increment | 1.3 (system part; interviews are in [02-interview-notes.md](02-interview-notes.md)) |
| Sprint | 1 |
| Owner (role / member) | Client Lead / M1 Vishwadeep Negi, with Solution Architect input (M2, not available) |
| Reviewer (different role) | Pending: no cross-role reviewer available in Sprint 1 |
| Status | Draft |
| Last updated | 2026-12-30 |

> Prepared by Vishwadeep Negi (M1). Team members were not available in Sprint 1.

**Purpose.** List every system a break touches: who owns it, what it holds, how we can reach it (API, file, batch or screen) and how sensitive its data is. This follows the Day 1 checklist (where the data lives, access, quality, volume, sensitivity, ownership). Markers: **S** said by a stakeholder · **M** measured in the synthetic pack · **A** assumed · **?** unknown.

## 1. Inventory

| # | System | Holds | Owner | Access for the pilot | Volume / shape | Sensitivity | Quality notes | Red flags / unknowns |
|---|--------|-------|-------|----------------------|----------------|-------------|---------------|----------------------|
| SY1 | **Trade capture** | Booked trades: ID, ISIN, side, quantity, price, counterparty, account | Front-office tech **?** (owner name unknown → Enterprise architect) | **Read-only** mock REST, wrapped as the MCP tool `get_trade` | 40,000 trades/day (brief); pack has 5,000 trades; sample has 10 (M) | Internal / Confidential (client accounts) | Treated as the "our value" source of truth (S, Ops lead) | Who approves a new read feed? **?** → architecture |
| SY2 | **SSI database** | Standing settlement instructions per counterparty: custodian, BIC, account number, place of settlement, valid-from date | **Reference data team** (S, Ops lead: changes go through a form) | **Read-only** mock REST, wrapped as the MCP tool `get_ssi`. **No writes, ever** | 150 counterparties in the pack; 6 in the sample (M) | **Confidential** (S, InfoSec). Account numbers are masked to the last 4 digits in logs and traces | "A few bad records a week", fixed by the reference data team (S) | SSI changes need a callback to a known number. Never from email (S, Compliance and Ops lead) |
| SY3 | **Confirmation platform** | Counterparty confirmations, PDFs and emails | Operations **?** | Files in S3. Text extraction with Textract or Bedrock | 60 confirmation PDFs in the pack (brief) | Confidential (counterparty data) | Free text and scanned PDFs (red flag on the Day 1 list) | Extraction accuracy is unknown → feasibility spike, Sprint 2 |
| SY4 | **Shared mailbox** | Counterparty emails, about a dozen templates | Ops team lead (S) | Exported to S3 as files (A). No live mailbox access in the pilot | About 400 outbound messages/day (S, Compliance); 120 emails in the pack; 2 in the sample (M) | Confidential. **Untrusted input**: may contain forwarded or injected text (S, InfoSec; M, `EM-0002`) | Templates untouched for 2 years (S). The mailbox can't show who changed what (S, Compliance) | Prompt-injection channel. See the risk register |
| SY5 | **Ops wiki** | 40+ SOPs and runbooks | Ops team lead / senior analysts (S) | Documents in S3, indexed in a knowledge base | 40 SOPs in the pack; 3 in the sample (M) | Internal | **SOPs overlap and some contradict** (S; M, pack README) | **SOP precedence rule unknown** → Ops lead (Day 3 follow-up) |
| SY6 | **Settlement Core (legacy)** | Final settlement instructions | **Core settlement system owner** (S) | **No API, and none will be built** (S). Flat batch file in at **18:00 IST**, response file out by **20:00 IST** (S, Core owner; M, SOP-002). Mocked as S3 drop and response folders | One file a day | Confidential | Only validated files where every line was human-approved are accepted (S) | A correction after 18:00 misses the day's cycle (matters for T+1) |
| SY7 | **Break tickets / ageing report** | Break tickets with timestamps, tags and resolution notes; ageing report | Ops team lead (S) | CSV/JSON export (pack: 300 tickets) | About 1,200 breaks/day (S); sample has 8 (M) | Internal | Elapsed time includes waiting for the counterparty (S), so it is not touch time | Touch vs wait split → data profiling ([07-data-profiling.md](07-data-profiling.md)) |
| SY8 | **Policy extracts** | Settlement-cycle and four-eyes policy (synthetic) | Compliance (S) | Documents (10 in the pack) | 10 docs | Internal | n/a | High-value threshold (about ₹5 crore, **A**: "don't guess it") → policy extract |

## 2. Access summary

```mermaid
flowchart LR
    subgraph RO["Read-only (pilot)"]
        SY1["Trade capture<br/>REST → MCP get_trade"]
        SY2["SSI DB<br/>REST → MCP get_ssi<br/>CONFIDENTIAL"]
        SY3["Confirmations<br/>S3 files"]
        SY4["Mailbox export<br/>S3 files · UNTRUSTED"]
        SY5["Ops wiki<br/>S3 → knowledge base"]
        SY7["Tickets<br/>CSV/JSON"]
    end
    subgraph W["Write path (human-approved only)"]
        SY6["Settlement Core<br/>batch file 18:00 IST<br/>response 20:00 IST"]
    end
    Copilot(("Copilot")) --> RO
    Copilot -. "approved lines only" .-> SY6
```

## 3. Decisions this inventory forces
- **Only one write path:** the 18:00 IST batch file, and every line in it needs analyst approval (four-eyes).
- **SSI data stays read-only and masked.** It is never changed from email content.
- **Email is untrusted input.** It is parsed, never obeyed.
- Data stays in the approved AWS region (S, InfoSec).

## 4. Open items
| Item | Owner | Due |
|------|-------|-----|
| Name the owners of trade capture and the confirmation platform | Client Lead → Enterprise architect | Sprint 2 |
| SOP precedence rule | Client Lead → Ops lead | Sprint 2 (was Day 3) |
| Confirm the Settlement Core batch file format spec | Solution Architect → Core owner | Sprint 3 (3.4) |
