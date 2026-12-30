# Settlement Desk Copilot (SDC): docs

Non-code artefacts for the SDC, the evolving project for Northbridge Securities (fictional): a multi-step AI copilot that helps settlement analysts clear trade breaks faster, without adding risk. A human approves every outbound message and every write.

The layout follows the **Engineering conventions** in the project brief ([Evolving_Project_Settlement_Desk_Copilot.pdf](../Evolving_Project_Settlement_Desk_Copilot.pdf), section 4).

| Folder | What goes here | Increments | Main sprint |
|--------|----------------|------------|-------------|
| [01-discovery](01-discovery/) | Stakeholders, interviews, pain points, system inventory, success criteria, problem statement | 1.1–1.5 | 1 |
| [02-value](02-value/) | Process maps, ROI model, token and cost model, value vs baseline, adoption plan, pilot-to-scale roadmap | 1.6, 1.7, 4.8 | 1, 4 |
| [03-options](03-options/) | Solution spectrum, options A/B/C trade-off matrix, recommendation, feasibility spike | 1.8 | 1 |
| [04-architecture](04-architecture/) | Architecture and AWS map, agent graph and state, tools and MCP, RAG design, integration, ADRs | 2.1–2.9, 3.1–3.4 | 2, 3 |
| [05-security](05-security/) | Data classification, IAM, threat model, guardrails, red team, compliance, panels, risk register | 3.5–3.9, 4.5 | 3 |
| [06-eval](06-eval/) | Eval strategy, metric map, golden sets, rubrics, eval reports, prompt comparisons | 2.5, 4.1–4.5 | 2, 4 |
| [07-runbook](07-runbook/) | Deployment, observability, CI/CD, production readiness, runbook, rollback, incident playbooks | 3.1–3.3, 4.3, 4.6, 4.7 | 3, 4 |

Sprint process material (plans, handovers, role logs, retros, gate reviews, readout decks) is kept in [../team/](../team/), not here.

## Conventions

- **Flat folders.** Documents sit directly in their folder: `NN-kebab-name.md`. Architecture decisions are `ADR-NNN-kebab-name.md` in `04-architecture/`.
- **Versions.** Use a `-v0`, `-v1` or `-v2` suffix. Never overwrite a version that a gate has accepted; add a new one.
- **Diagrams as code.** Use Mermaid in Markdown. Screenshots alone are not enough.
- **Header.** Every document starts with this block:

  ```
  | Field | Value |
  |-------|-------|
  | Increment | e.g. 1.4 |
  | Sprint | 1 |
  | Owner (role / member) | Client Lead / M1 |
  | Reviewer (different role) | Trust and Eval / M5 |
  | Status | Draft / In review / Accepted / Superseded |
  | Last updated | YYYY-MM-DD |
  ```
- **Rules from the brief:**
  - Keep PRs small, one per increment, each reviewed by someone **in a different role**.
  - Say in the PR description when a commit was AI-assisted. The author must be able to explain every line.
  - No real client data, no secrets, no model keys. Use only the synthetic data pack in [../data/](../data/).
  - From Sprint 4 on, every PR that changes prompts or retrieval runs the offline eval before merging.

## Glossary

| Term | Meaning |
|------|---------|
| Trade break | The firm's record and the counterparty's record do not agree, so the trade cannot settle on time |
| Settlement fail | A break left unresolved past settlement date: penalties, funding cost, client complaints, regulatory reporting |
| SSI | Standing settlement instructions: where and how a counterparty settles |
| Allocation | Splitting a block trade across client accounts |
| Confirmation / affirmation | The counterparty agrees the trade details |
| T+1 / T+2 | Settlement one or two business days after the trade date |
| SOP | Standard operating procedure in the Ops wiki |
| Four-eyes | A second person approves before anything is sent or written |
| Golden set | Labelled cases used to measure the copilot against the success criteria |
