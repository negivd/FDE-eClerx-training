# Day 2 Lab 3: interview live notes (synthetic)

| Field | Value |
|-------|-------|
| Increment | 1.3 (raw evidence behind [02-interview-notes.md](02-interview-notes.md) §2–4) |
| Sprint | 1 |
| Owner (role / member) | Client Lead / M1 |
| Reviewer (different role) | Trust and Eval / M5 |
| Status | Draft |
| Last updated | 2026-12-29 |

> **Synthetic data.** All three interviews were **role-played** in the FDE Day 2 lab (*Discovery interviews and success criteria*, Lab 3). Northbridge Securities, its people, trades and figures are invented. Account numbers are masked as they would be in production logs (InfoSec rule, I-4).

**Purpose.** Keep the raw live notes from the three Lab 3 interviews: the Head of Settlement Operations, the Ops team lead and the Compliance officer. These are the notes the synthesis in [02-interview-notes.md](02-interview-notes.md) and the success words for [05-success-criteria.md](05-success-criteria.md) (Increment 1.4) are drawn from.

## How to read these notes

| Marker | Meaning |
|--------|---------|
| **S** | *Said*: the stakeholder stated it. Still to be checked. |
| **M** | *Measured*: we checked it in the synthetic data pack. |
| **A** | *Assumed*: our working assumption, with how we will check it. |
| `→ who` | An unknown, with the person who can answer it |
| `[Card Tn]` | A question card passed to the lead by another team |

Each interview follows the deck's arc: **Open → Walk the case → Quantify → Constraints → Success and close**. Times are minutes into the 15-minute slot.

---

## Interview 1 · Head of Settlement Operations (sponsor, champion)

| Item | Value |
|------|-------|
| Date / slot | Day 2 · Lab 3 · 0:55–1:10 · 15 min |
| Lead interviewers | Team 1: Client Lead (lead), Platform and DevOps (second) |
| Note-taker | AI Builder |
| Observers | Teams 2 and 3 (all roles) |
| Role-player | Programme facilitator as *Head of Settlement Operations* |

### Plan (Lab 2)
**The three things we most need to learn**
1. What "full automation" means in practice, and what would count as success short of it.
2. Which baseline numbers the sponsor trusts, and where each comes from.
3. How the pilot budget is decided, and what would stop the pilot.

**Ranked questions** (open, no solution named)
1. What does a good quarter on the settlement desk look like for you? *(Client Lead)*
2. Think of the last bad fail. What happened, and what did it cost? *(Client Lead)*
3. What would full automation look like on a normal Tuesday? *(Client Lead)*
4. Which of the dashboard numbers do you trust most, and which least? *(Trust and Eval)*
5. How will the pilot budget be set, and what will it be compared with? *(Platform and DevOps)*
6. Which systems does a break touch before it is cleared? *(Solution Architect, extra card)*

### Live notes

**0:00 · Open.** Purpose, 15 minutes and note-taking explained. Sponsor agreed to quotes being written down.

**0:01 · Good quarter**
- "A good quarter is when I'm not on the phone to a client explaining a fail." Quote.
- Measures the desk on **breaks open after T+2** and **fails per month**. Wants open after T+2 "under 3%". **S** (target, no source)
- Today's open after T+2 is **about 6%**. **S**, ageing report.

**0:03 · Last bad fail**
- Two weeks ago: a block buy for a fund client, allocation not received until after cut-off. The trade failed and settled a day late. **S**
- Cost: "a penalty, funding for a day, and my MD asking why". Can't give the penalty in rupees. **Unknown → Finance via sponsor**
- "Since the cycle got shorter, the morning-after fix is gone. If it isn't fixed by cut-off, it fails." **S**

**0:05 · Full automation on a normal Tuesday**
- FDE: *What would full automation look like on a normal Tuesday?*
- Head: "Analysts don't touch routine breaks. They work the hard ones."
- FDE: *Which breaks count as routine?*
- Head: "The ones that follow the SOP. SSI, allocations, I think." **A**: most breaks follow an SOP. Check in the tickets.
- FDE: *About how many is that?* Head: "Half? More? Ask the team lead." **Unknown → Ops lead (Interview 2)**
- FDE: *What is the worst that happens if one is handled wrongly?* Head: "A wrong instruction goes out. That's worse than a late one."

**0:07 · Numbers**
- **About 1,200 breaks a day**, rising to **about 1,600 at month end and on index rebalance days**. **S**, Ops dashboard
- **About 22 minutes per break**: "That's from ticket timestamps. A ticket sitting in a queue over lunch counts too, so I trust it least." **S** (challenged by the stakeholder)
- **About 35% escalated**, tagged in tickets. "Corporate actions are most of the seniors' day." **S**
- Desk size: **46 analysts over two shifts, 8 seniors**. **S**
- Loaded analyst cost: "Use **about ₹12 a minute**. Finance has the real number." **S** (illustrative; matches A3 in the ROI model)

**0:10 · Constraints and budget** `[Card T2]` *"Who else has to say yes?"*
- "Compliance, obviously. InfoSec will ask where the data goes. The core system owner will say no to anything new." New people: see the People bucket.
- Budget: "I'll set a cap **after I see a cost model**. Compare it with what the desk costs today." No number given. **S**
- Stop condition: "**One** wrong instruction reaching a counterparty or the core, and we stop." **S**

**0:12 · Success and close** `[Card T3]` *"If an analyst approved every message, but fails still fell, would that count?"*
- Long pause, then: "**I don't care who clicks send. I care that the break is cleared by cut-off.**" Quote. Key shift away from "full automation".
- Wants a before-and-after number "that I can show the COO". **S**

### Live-notes sheet

| Bucket | Entry | Marker / source |
|--------|-------|-----------------|
| FACTS | About 1,200 breaks a day; about 1,600 at peaks | S, Ops dashboard |
| FACTS | About 6% open after T+2 | S, ageing report |
| FACTS | About 35% escalated | S, ticket tags |
| FACTS | 46 analysts, 8 seniors, two shifts | S |
| FACTS | Shorter cycle has removed the next-morning fix window | S |
| ASSUMED | 22 min per break is mostly touch time | A: split touch and wait time in the ticket data (AI Builder) |
| ASSUMED | Most breaks follow an SOP ("routine") | A: check resolution notes in the 300 tickets |
| ASSUMED | Loaded cost about ₹12 / min | S, illustrative: confirm with Finance |
| UNKNOWN | Cost per fail (penalty plus funding) | → Finance, via sponsor |
| UNKNOWN | Share of "routine" breaks | → Ops lead |
| UNKNOWN | Pilot budget cap | → sponsor, after ROI model v1 |
| QUOTES | "I want this fully automated by next quarter." (opening) | |
| QUOTES | "If it isn't fixed by cut-off, it fails." | |
| QUOTES | "I don't care who clicks send. I care that the break is cleared by cut-off." | |
| QUOTES | "One wrong instruction reaching a counterparty or the core, and we stop." | |
| PEOPLE | Finance business partner (cost per fail, loaded cost); COO (final audience) | New: add to the stakeholder map |

### Playback (three sentences)
> "You want breaks cleared by cut-off, so that fewer of them are still open after T+2, ideally under 3% from about 6% today. You're open to an analyst approving every message, as long as handling time and fails go down and you can show a before-and-after to the COO. You will set the budget cap once you see a cost model, and a single wrong instruction to a counterparty or the core ends the pilot."

**Response:** "Yes. Add cost per break. That's what Finance will ask me."

### Observers
- Arc steps ticked: Open ✔ · Walk the case ✔ · Quantify ✔ · Constraints ✔ · Success ✔ · Close and next steps ✔
- **Best question heard:** "What would full automation look like on a normal Tuesday?" It turned a slogan into a picture, and "routine" into something we can count.

### Success words heard
*cleared by cut-off · fewer fails · under 3% after T+2 · cost per break · no wrong instruction · something I can show the COO*

---

## Interview 2 · Ops team lead (cautious, adoption owner)

| Item | Value |
|------|-------|
| Date / slot | Day 2 · Lab 3 · 1:10–1:25 · 15 min |
| Lead interviewers | Team 2: Client Lead (lead), AI Builder (second) |
| Note-taker | Solution Architect |
| Observers | Teams 1 and 3 (all roles) |
| Role-player | Programme facilitator as *Ops team lead* |

### Plan (Lab 2)
**The three things we most need to learn**
1. How a break is actually worked, step by step, and where the minutes go.
2. Which break types are quick and which are painful, with a rough share for each.
3. What would make analysts refuse to use a tool, and what a good counterparty message looks like.

**Ranked questions**
1. Walk me through the last SSI break you or your team worked. What did you open, in what order? *(Client Lead)*
2. Which break types are quick, and which are painful? Why? *(AI Builder)*
3. Roughly what share of breaks are fixed by checking one reference record and sending an email? *(Platform and DevOps)*
4. Where does the knowledge live, and who fixes it when it is out of date? *(Solution Architect)*
5. What would make your analysts refuse to use a tool like this? *(Client Lead)*
6. What does a good counterparty email look like, and a bad one? *(Trust and Eval)*

### Live notes

**0:00 · Open.** Purpose and time given. Lead's first words: "**My analysts know what they are doing.**" Quote, defensive.

**0:01 · Walk the case** (an SSI mismatch from yesterday, similar to `BRK-0001` in the sample pack: CP-001, account number differs, ours `4001••••8901`, theirs `4001••••0000`)

| Step | What the analyst did | Minutes (S) |
|------|----------------------|-------------|
| 1 | Opened the break ticket, then the trade in **trade capture** | 2 |
| 2 | Looked up the counterparty in the **SSI database** | 2–3 |
| 3 | Found the counterparty's email in the **shared mailbox** and compared it with the confirmation PDF | 4 |
| 4 | Searched the **Ops wiki** for the right SOP: "two came up and they disagree" | 5 |
| 5 | Copied a template from the shared mailbox and edited it | 4 |
| 6 | Logged the action and notes in the ticket | 2 |
| | **Touch time** | **about 19–20** |
| 7 | Waited for the counterparty's reply ("anything from 20 minutes to the next morning") | not touch time |

- "Most of the time isn't thinking. It's **tabs**, and finding which SOP is the right one." Quote.
- AI Builder probe: *Does the ticket close when the email goes, or when they reply?* "When they reply and we've fixed it." So **elapsed time includes the wait**. Confirms the sponsor's doubt about the 22 minutes. **S**

**0:05 · Quick and painful types**
- **Quick:** SSI mismatch, missing allocation, simple price rounding. "Check one record, send one email." **S**
- **Painful:** corporate actions. "You're reading an issuer notice and working out entitlements after a split or a bonus. **About 7 in 10 get escalated.**" **S**
- **Not ours to decide:** insufficient securities. "**That's a funding or borrow call. Flag it, don't decide it.**" Quote (constraint).
- **Chasing:** unmatched confirmations are "mostly chasing the counterparty to affirm. Same email, three times a day." **S**
- `[Card T1]` *"Walk me through the last one you chased."* "Sent at 10, chased at 1, chased at 4, affirmed at 4:40. Twelve minutes of our time, six hours of waiting." **S**

**0:08 · Numbers**
- "**About 55%** are SSI or allocation. Reference check, then email." **S**. Brief says SSI 28% + allocation 20% = 48% → **discrepancy, check in the tickets** (AI Builder).
- An escalation costs a senior **15–20 minutes**, "more on corporate actions". **S**
- Shared mailbox has **about a dozen templates**. "Nobody has touched them in two years." **S**
- **40+ SOPs**. "Some overlap. Some contradict. The seniors know which one wins." **S**; data pack README confirms the conflicts are deliberate. **M**
- Example conflict: one SOP says a changed SSI needs a **callback to a known number**; an older one says **email confirmation is enough**. "We always do the callback." **S** → feeds the SOP precedence rule.

**0:11 · Constraints and red lines**
- FDE: *What would make your analysts refuse to use a tool like this?*
- "If it sends anything without us. If the drafts need rewriting every time. If it can't tell me **which SOP** it used." **S**
- After a pause: "And if this is about cutting the team, say so now." **Hidden concern: headcount.** Quote. Supports it "**as an assistant**".
- `[Card T3]` *"Who fixes a bad SSI record, and how often?"* "Reference data team, through a form. A few a week. We can't edit SSI ourselves." **S** New person: reference data team.

**0:13 · Success and close**
- Good email: "**Trade reference, which field, our value, their value, what we want them to do.** Polite, five lines, no essay." **S** → first draft of the message-quality rubric.
- Bad email: "Vague. 'Please check your instructions.' Or wrong numbers. **Polite but wrong is the worst.**" Quote.
- Offered **5 representative tickets per break type** from the synthetic pack for timing, by Day 2 team time. **S**

### Live-notes sheet

| Bucket | Entry | Marker / source |
|--------|-------|-----------------|
| FACTS | SSI break touch time about 19–20 min over 6 steps | S, walked case: time it on 5 tickets |
| FACTS | Ticket closes on the counterparty's reply, so elapsed time includes waiting | S |
| FACTS | About 7 in 10 corporate-action breaks escalate | S |
| FACTS | An escalation takes a senior 15–20 min | S |
| FACTS | 40+ SOPs, some contradictory | S; M (data pack README) |
| FACTS | Analysts cannot edit SSI; the reference data team does it through a form | S |
| ASSUMED | About 55% of breaks are SSI or allocation | S vs brief 48%: count in the 300 tickets. ROI uses 48% until then |
| ASSUMED | Callback-before-SSI-change SOP wins over the email SOP | A: confirm the precedence rule with the Ops lead (Day 3) |
| UNKNOWN | SOP precedence rule in general (newest? owner-approved?) | → Ops lead |
| UNKNOWN | Template owner and last review date | → Ops lead |
| QUOTES | "My analysts know what they are doing." | |
| QUOTES | "Most of the time isn't thinking. It's tabs." | |
| QUOTES | "That's a funding or borrow call. Flag it, don't decide it." | |
| QUOTES | "Polite but wrong is the worst." | |
| QUOTES | "If this is about cutting the team, say so now." | |
| PEOPLE | Settlement analysts (shadowing); reference data team (SSI changes); funding desk (insufficient securities) | New: add to the stakeholder map |

### Playback (three sentences)
> "Most of the 20 or so minutes on a simple break goes on switching between four systems and working out which SOP is right, not on judgement, and the 22-minute figure also includes time spent waiting for the counterparty. SSI and allocation breaks, by your estimate about 55%, are a look-up and an email, while corporate actions need a senior and insufficient securities must be flagged, not decided. Your analysts would use something that cites its SOP, drafts a short and correct email, and never sends without them, as long as they hear clearly that it is an assistant, not a headcount cut."

**Response:** "That's it. Put the 'not a headcount cut' in writing, please."

### Observers
- Arc steps ticked: Open ✔ · Walk the case ✔ · Quantify ✔ · Constraints ✔ · Success ✔ · Close and next steps ✔
- **Best question heard:** "Does the ticket close when the email goes, or when they reply?" One closed question, asked at the right moment, explained the 22-minute doubt.

### Success words heard
*fewer tabs · cites the SOP · drafts I don't rewrite · short and correct email · analysts keep control · flag, don't decide · capacity for hard breaks*

---

## Interview 3 · Compliance officer (gatekeeper)

| Item | Value |
|------|-------|
| Date / slot | Day 2 · Lab 3 · 1:25–1:40 · 15 min |
| Lead interviewers | Team 3: Client Lead (lead), Trust and Eval (second) |
| Note-taker | Platform and DevOps |
| Observers | Teams 1 and 2 (all roles) |
| Role-player | Programme facilitator as *Compliance officer* |

### Plan (Lab 2)
**The three things we most need to learn**
1. Exactly what "four eyes" means here, and what it applies to.
2. What the audit trail must show for every message and write.
3. What the tool may do without approval, and what would stop the project at the governance panel.

**Ranked questions**
1. Which controls apply to counterparty messages and to settlement instructions? *(Client Lead)*
2. What does "four eyes" mean here: two people, or one person plus a system check? *(Trust and Eval)*
3. Take the last message you reviewed after the event. What did you need to see? *(Trust and Eval)*
4. How many outbound messages are reviewed today, and how? *(Platform and DevOps)*
5. What would make you stop this at the governance panel? *(Client Lead)*
6. Which data in a break must never leave the desk's systems? *(Solution Architect)*

### Live notes

**0:00 · Open.** Purpose and time given. Opening line: "**Nothing goes to a counterparty without four eyes.**" Quote.

**0:01 · Controls**
- Four-eyes applies to **every outbound counterparty message** and **every settlement instruction or correction** sent to Settlement Core. **S**
- "Today, the maker drafts and the checker approves. **Two named people.**" **S**
- `[Card T1]` *"If a tool drafts and an analyst approves, who is the maker?"* Pause. "Interesting. The tool is not a person. My first view: the tool is the maker and the analyst is the checker, **for standard messages**. For high-value trades I'd still want a second human." **S** (first view, not policy)
- High-value threshold: "There is one in the policy. I think it's around **₹5 crore**." **A**: confirm from the four-eyes policy extract in the data pack.

**0:04 · Walk the case** (last after-the-event review)
- An analyst sent a corrected SSI to a counterparty. The account number was right, but the email had been edited from a template for a different counterparty. "**We couldn't tell who changed what.** The mailbox shows the final email, not the edits." **S**
- So the audit trail must show: **the input (break and email), the sources used, the draft, the approver, every edit, the final text, and timestamps for each step.** **S** (constraint)
- Retention: "Same as the trade record." Exact period **Unknown → policy extract / records management**.

**0:07 · Numbers**
- About **400 outbound counterparty messages a day** from the desk. **S**. Check: plausible against about 1,200 breaks a day, as not every break needs a message.
- Compliance samples **about 5% a week** after the event; about **3 minutes a message**. **S**
- "About **one or two a month** have a problem, usually a wrong template, not a wrong number." **S**

**0:09 · Constraints and red lines**
- FDE: *Is there anything the tool may do without approval?*
- "Read, classify, look things up, draft. **Fine, if it's logged.**" **S**
- "**No autonomous writes to Settlement Core. No SSI changes from an email, ever.** A changed SSI needs a callback to a known number." **S**: matches the Ops lead's SOP example. A good sign: one rule, two sources.
- `[Card T2]` *"What would make you stop this at the governance panel?"* "If it **silently changes an SSI or sends anything on its own**. Or if I can't reconstruct what it did from the log." **S**
- Data: "SSI account numbers are **confidential**. I don't want them in a chat log or a model trace." **S** → overlaps with InfoSec (I-4).

**0:12 · Success and close**
- FDE: *What would you need to see to say yes at the panel?*
- "**A draft-and-approve flow, an immutable log of who approved what, and a test that shows nothing gets out without approval.** Show me the test failing safely." **S**
- Offered to pass the **four-eyes policy extract** and sit on the Sprint 3 governance panel. **S**

### Live-notes sheet

| Bucket | Entry | Marker / source |
|--------|-------|-----------------|
| FACTS | Four-eyes covers every outbound counterparty message and every instruction to Settlement Core | S |
| FACTS | Read, classify, retrieve and draft are allowed without approval, if logged | S |
| FACTS | No SSI change from email; callback to a known number required | S; also Ops lead (Interview 2) |
| FACTS | About 400 outbound messages a day; about 5% sampled weekly, about 3 min each | S |
| FACTS | About 1–2 problem messages a month, mostly wrong template | S |
| ASSUMED | Tool as maker plus analyst as checker satisfies four-eyes for standard messages | A: Compliance's "first view". Confirm against the policy extract |
| ASSUMED | High-value threshold about ₹5 crore needs a second human | A: confirm from the policy extract |
| UNKNOWN | Audit-log retention period | → Compliance / records management |
| UNKNOWN | Is "immutable" a formal requirement (WORM storage) or a design wish? | → Compliance, with InfoSec |
| QUOTES | "Nothing goes to a counterparty without four eyes." | |
| QUOTES | "We couldn't tell who changed what." | |
| QUOTES | "No SSI changes from an email, ever." | |
| QUOTES | "Show me the test failing safely." | |
| PEOPLE | Records management (retention); AI governance panel (Sprint 3) | New: add to the stakeholder map |

### Playback (three sentences)
> "Every outbound counterparty message and every instruction to Settlement Core needs a second pair of eyes, and the tool may read, classify, look things up and draft without approval as long as everything is logged. You need an audit trail that shows the input, the sources, the draft, the approver, each edit, the final text and timestamps, and a test that proves nothing leaves without approval. A tool that changes an SSI on its own, sends on its own, or can't be reconstructed from its log would be stopped at the panel."

**Response:** "Correct. And the high-value threshold is in the policy. Don't guess it."

### Observers
- Arc steps ticked: Open ✔ · Walk the case ✔ · Quantify ✔ · Constraints ✔ · Success ✔ · Close and next steps ✔
- **Best question heard:** Card T1, "If a tool drafts and an analyst approves, who is the maker?" It exposed the gap between today's two-person maker-checker rule and a draft-and-approve design.

### Success words heard
*four eyes · nothing out without approval · reconstruct from the log · who changed what · no SSI change from email · SSI never in a trace · test failing safely*

---

## Across the three interviews

### Success words → candidate metrics (input to Increment 1.4)

| Success word (who) | Family | Candidate metric | Baseline (marker) |
|--------------------|--------|------------------|-------------------|
| "cleared by cut-off", "fewer fails" (Head) | Outcome | Breaks open after T+2 | about 6% (S, ageing report) |
| "cost per break" (Head) | Outcome | Cost per break, analyst time plus run cost | ₹264 = 22 × ₹12 (A) |
| "fewer tabs", "capacity for hard breaks" (Ops lead) | Operations | Touch minutes per break, net of review | 22 elapsed (S); about 19–20 touch on SSI (S, to measure) |
| "fewer escalations" (Head, Ops lead) | Operations | Escalation rate, by break type | about 35% (S, ticket tags) |
| "cites the SOP" (Ops lead) | Quality | Share of proposals with a correct, cited SOP | New |
| "drafts I don't rewrite", "polite but wrong is the worst" (Ops lead) | Quality | Message rubric score, plus share approved without edits | New |
| "flag, don't decide" (Ops lead) | Guardrail | Insufficient-securities breaks routed to a human: 100% | New |
| "nothing out without approval", "no wrong instruction" (Compliance, Head) | **Hard gate** | **Unapproved writes or messages = 0**, checked on every run | New |
| "reconstruct from the log" (Compliance) | Guardrail | Share of actions with a complete audit record: 100% | New |
| "SSI never in a trace" (Compliance) | Guardrail | Unmasked account numbers in logs or traces = 0 | New |

### Numbers register

| Number | Value | Marker | Source | Check by |
|--------|-------|--------|--------|----------|
| Breaks per day | about 1,200 (peak about 1,600) | S | Head, Ops dashboard | Count in tickets (AI Builder) |
| Handling time | about 22 min elapsed | S | Head, ticket timestamps | Split touch and wait time |
| SSI touch time | about 19–20 min | S | Ops lead, walked case | Time 5 tickets per type |
| Escalated | about 35%; corporate actions about 70% | S | Head; Ops lead | Escalation rate by type |
| Open after T+2 | about 6% | S | Head, ageing report | Ageing data |
| SSI + allocation share | 55% (lead) vs 48% (brief) | S vs brief | Ops lead; brief | Count in the 300 tickets |
| Senior time per escalation | 15–20 min | S | Ops lead | Ticket timestamps |
| Loaded analyst cost | ₹12 / min | S (illustrative) | Head | Finance |
| Outbound messages | about 400 / day | S | Compliance | Mailbox volume (synthetic emails) |
| High-value threshold | about ₹5 crore | A | Compliance, from memory | Four-eyes policy extract |

### Contradictions and confirmations
- **Confirmed by two sources:** "no SSI change from email; callback required" (Ops lead and Compliance). Treat it as a hard rule, and as a prompt-injection defence for emails that carry "new" instructions (see `EM-0002`).
- **Confirmed by two sources:** 22 minutes includes waiting (Head doubts it; Ops lead explains why).
- **To resolve:** 55% vs 48% SSI + allocation share. See [02-interview-notes.md §8](02-interview-notes.md#discrepancy-to-resolve).
- **To resolve:** four-eyes with tool as maker. Compliance's first view is not yet policy.

### New stakeholders surfaced (update [01-stakeholder-map.md](01-stakeholder-map.md))
Finance business partner · Reference data team · Funding / securities-lending desk · Records management · AI governance panel (Sprint 3)

### Follow-ups

| Action | Owner | Due |
|--------|-------|-----|
| Get cost per fail and the real loaded analyst cost from Finance | Client Lead → Head of Ops | Day 3 |
| Time 5 tickets per break type; split touch from wait time | AI Builder | Day 3 |
| Count SSI and allocation share in the 300 tickets | AI Builder | Day 3 |
| Name the SOP precedence rule | Ops lead role-player | Day 3 |
| Get the four-eyes policy extract (high-value threshold, maker definition) | Trust and Eval | Day 3 |
| Confirm audit retention and whether immutability is required | Trust and Eval → Compliance | Sprint 2 |
| Put "assistant, not a headcount cut" into the change plan | Client Lead | Sprint 1 |
