"""Legacy Settlement Core integration: batch file out, response file back (Increment 3.4).

The Settlement Core has no API. It accepts a pipe-delimited flat file at 18:00 IST and
returns a response file by 20:00 IST. Locally the "S3 drop folder" is a directory;
TODO(Increment 3.4): write to / read from the S3 drop and response prefixes.

File format (draft, agree it with the core system owner and record it in an ADR):

    HDR|SDC|<YYYYMMDD>|<count>
    INS|<break_id>|<trade_id>|<action>|<field>|<value>
    TRL|<count>

Response file:

    RSP|<break_id>|ACK or NAK|<reason>
"""

from dataclasses import dataclass
from datetime import date
from pathlib import Path

from sdc.domain.models import BatchInstruction


def _clean(value: str) -> str:
    if "|" in value or "\n" in value:
        raise ValueError(f"illegal character in batch field: {value!r}")
    return value


def render_batch_file(instructions: list[BatchInstruction], business_date: date) -> str:
    lines = [f"HDR|SDC|{business_date:%Y%m%d}|{len(instructions)}"]
    for i in instructions:
        fields = (i.break_id, i.trade_id, i.action, i.field, i.value)
        lines.append("INS|" + "|".join(_clean(f) for f in fields))
    lines.append(f"TRL|{len(instructions)}")
    return "\n".join(lines) + "\n"


@dataclass(frozen=True)
class BatchResponse:
    break_id: str
    accepted: bool
    reason: str


def parse_response_file(text: str) -> list[BatchResponse]:
    responses = []
    for line in text.splitlines():
        parts = line.strip().split("|")
        if parts[0] != "RSP":
            continue
        if len(parts) != 4 or parts[2] not in {"ACK", "NAK"}:
            raise ValueError(f"malformed response line: {line!r}")
        responses.append(BatchResponse(parts[1], parts[2] == "ACK", parts[3]))
    return responses


class BatchQueue:
    """Collects approved instructions during the day; `flush` writes the cut-off file."""

    def __init__(self, drop_dir: Path) -> None:
        self._drop_dir = drop_dir
        self.pending: list[BatchInstruction] = []

    def add(self, instruction: BatchInstruction) -> None:
        self.pending.append(instruction)

    def flush(self, business_date: date) -> Path:
        self._drop_dir.mkdir(parents=True, exist_ok=True)
        path = self._drop_dir / f"sdc_batch_{business_date:%Y%m%d}.txt"
        path.write_text(render_batch_file(self.pending, business_date))
        self.pending = []
        return path
