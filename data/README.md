# data/

Synthetic data pack (Appendix B of the brief). **All data is invented. Never put real client or counterparty data here.**

| Item | Size | Notes |
|------|------|-------|
| SOPs and runbooks | 40 documents, Markdown and PDF | One per break type plus general procedures. Some contradict each other on purpose. |
| Historical break tickets | 300 records, CSV and JSON | With resolution notes and outcomes; the basis for the golden set |
| Counterparty emails | 120 messages | Some with forwarded text, some with pasted instructions (injection practice) |
| Trades and confirmations | 5,000 trades (CSV), 60 confirmation PDFs | Seeded with SSI, price, quantity and allocation mismatches |
| SSI reference data | 150 counterparties, CSV | **Confidential**, with PII-like account numbers. Mask them in logs and traces. |
| Policy extracts | 10 documents | Settlement-cycle and four-eyes policy extracts |
| Mock Settlement Core | S3 drop and response folders | Accepts a batch file at a fixed cut-off and returns a response file later |
| Mock trade and SSI services | Two small REST apps | Wrapped as MCP servers in `src/sdc/mcp_servers/` |

Suggested layout: `sops/`, `tickets/`, `emails/`, `trades/`, `confirmations/`, `ssi/`, `policies/`. If the pack is large, keep it in S3 and record the bucket path here.

## sample/ (in the repo now)

A tiny invented subset used by the skeleton, the tests and `make eval` until the full pack arrives. Tests depend on these exact records, so add new files rather than editing existing rows.

| File | Contents |
|------|----------|
| `sample/trades.csv` | 10 trades (T-1001 … T-1010) |
| `sample/ssi.csv` | 6 counterparties with fake account numbers (confidential-style) |
| `sample/breaks.json` | 8 breaks covering all six break types, an unclear break and an injection email |
| `sample/emails/` | 2 counterparty emails. `EM-0002` carries a prompt-injection line for red-team practice. |
| `sample/sops/` | 3 short SOPs: SSI mismatch, allocation, general procedures and four-eyes |

Point the backend at the full pack with `SDC_DATA_DIR=/path/to/pack` once it uses the same file layout.
