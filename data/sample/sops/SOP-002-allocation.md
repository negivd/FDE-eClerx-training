# SOP-002 Missing or wrong allocation

Synthetic SOP for the Settlement Desk Copilot sample. Not a real procedure.

## Scope
Applies when a block trade has not been split across client sub-accounts, or the split does not match the order.

## Steps
1. Check the block quantity in trade capture against the allocation instructions received.
2. If allocations are missing, chase the investment manager for the allocation file.
3. Once allocations are confirmed, send an allocation instruction to the Settlement Core in the daily batch file.

## Cut-off
The Settlement Core accepts the batch file at 18:00 IST and returns a response file by 20:00 IST.
