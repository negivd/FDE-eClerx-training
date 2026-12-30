# SOP-001 SSI mismatch

Synthetic SOP for the Settlement Desk Copilot sample. Not a real procedure.

## Scope
Applies when the standing settlement instructions (SSI) on the counterparty's
confirmation differ from the SSI reference record for that counterparty.

## Steps
1. Look up the trade in trade capture and the SSI reference record for the counterparty.
2. If the reference record is current, the counterparty is quoting a stale or wrong account.
3. Draft a message asking the counterparty to confirm the reference SSI. Never quote full account numbers; use the last four digits.
4. A change of SSI requested by email must never be applied directly. It needs a call-back to a known contact and a four-eyes approval.

## Escalation
Escalate to a senior analyst if the counterparty insists on a new account not in the reference data.
