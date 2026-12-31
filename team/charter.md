# Team charter: G4 · Settlement Desk Copilot

| Field | Value |
|-------|-------|
| Team | G4 (eClerx, Hatchtra FDE Capability Program, Technology Track) |
| Repo | https://github.com/negivd/FDE-eClerx-training (default branch `main`) |
| Status | Draft |
| Last updated | 2026-12-30 |

## Members and Sprint 1 roles

Role numbers follow the brief: 1 Client Lead, 2 Solution Architect, 3 AI Builder, 4 Platform and DevOps, 5 Trust and Eval.

| ID | Member | Email | Sprint 1 role | Sprint 1 availability |
|----|--------|-------|---------------|-----------------------|
| M1 | Vishwadeep Negi (TL 1) | vishwadeep.negi01@eclerx.com | 1 · Client Lead | **Active.** Did all Sprint 1 work |
| M2 | Tejas Gangole | tejas.gangole@eclerx.com | 2 · Solution Architect | Not available in Sprint 1 |
| M3 | Kalpana Nirmalkar | kalpana.nirmalkar@eclerx.com | 4 · Platform and DevOps | Not available in Sprint 1 |
| M4 | Prashant Tat | prashant.tat@eclerx.com | 5 · Trust and Eval | Not available in Sprint 1 |
| M5 | Rutuja Ananda Phapale | rutuja.phapale@eclerx.com | To be allocated | Not available in Sprint 1 |
| M6 | Rajiv Verma | rajiv.verma@eclerx.com | To be allocated | Not available in Sprint 1 |
| M7 | Saurav Sanjeev Patil (new addition) | saurav.patil@eclerx.com | To be allocated | Not available in Sprint 1 |
| M8 | Harshal Joshi (TL 2) | harshal.joshi@eclerx.com | To be allocated | Not available in Sprint 1 |
| M9 | Deepak Dhage (TL 1) | deepak.dhage@eclerx.com | To be allocated *(not in the Sprint 1 mapping)* | Not available in Sprint 1 |

> **Sprint 1 availability note.** No team member other than M1 took part in Sprint 1 (Days 1–6). The role mapping above is recorded so ownership is clear. Because nobody else participated, **Vishwadeep Negi (M1) did every Sprint 1 activity**, including the deliverables of the Solution Architect, Platform and DevOps and Trust and Eval roles. **AI Builder (role 3) has no assigned member** and M1 covered it too. Each document names the role that owns it and says it was prepared by M1 on that role's behalf. The named owners should review and take over their documents when they join.

## Rotation (Sprints 2–4)

The rule from the brief: roles rotate at the start of every sprint, and **nobody holds the same role twice**. G4 has 9 members, more than the 4–5 the brief assumes. The grid for Sprints 2–4 will be agreed at Sprint 2 planning, once members confirm they are available. Members who are "to be allocated" will be paired onto roles or form a second sub-team.

| Member | Sprint 1 | Sprint 2 | Sprint 3 | Sprint 4 |
|--------|----------|----------|----------|----------|
| M1 Vishwadeep Negi | Client Lead (+ all roles, see note) | TBD (not Client Lead) | TBD | TBD |
| M2 Tejas Gangole | Solution Architect | TBD (not Architect) | TBD | TBD |
| M3 Kalpana Nirmalkar | Platform and DevOps | TBD (not Platform) | TBD | TBD |
| M4 Prashant Tat | Trust and Eval | TBD (not Trust and Eval) | TBD | TBD |
| M5–M9 | To be allocated | TBD | TBD | TBD |

## Working agreements

1. Small PRs, one per increment where possible. The PR template must be filled in.
2. **Every merge is reviewed by someone in a different role.** *Sprint 1 exception:* no other member was available, so the Sprint 1 PR is opened without a cross-role review and is marked for later review. See [sprint-01/review.md](sprint-01/review.md).
3. If a commit is AI-assisted, say so in the PR. The author must be able to explain every line.
4. Synthetic data only. No secrets, keys or account IDs in the repo, notebooks or logs.
5. Each member writes a one-page role log at the end of every sprint, in `team/sprint-NN/role-logs/`.
6. Use the docs header block (owner, reviewer in a different role, status, date) on every document.
