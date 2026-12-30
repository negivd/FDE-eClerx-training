"""Outbound counterparty messages. Only the agent's `act` node, after approval, calls this.

Locally messages are written as JSON files so they can be inspected; nothing is emailed.
TODO(Increment 3.3): hand off to the ops console / mail gateway via SQS.
"""

import json
from dataclasses import dataclass, field
from pathlib import Path

from sdc.domain.models import Proposal


@dataclass
class Outbox:
    directory: Path | None = None  # None = keep in memory only (tests)
    sent: list[dict[str, str]] = field(default_factory=list)

    def send(self, break_id: str, proposal: Proposal, approved_by: str) -> None:
        message = {
            "break_id": break_id,
            "subject": proposal.subject,
            "body": proposal.body,
            "approved_by": approved_by,
        }
        self.sent.append(message)
        if self.directory is not None:
            self.directory.mkdir(parents=True, exist_ok=True)
            (self.directory / f"{break_id}.json").write_text(json.dumps(message, indent=2))
