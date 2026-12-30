from datetime import date
from pathlib import Path

import pytest

from sdc.domain.models import BatchInstruction
from sdc.integrations.settlement_batch import BatchQueue, parse_response_file, render_batch_file

INSTRUCTION = BatchInstruction(
    break_id="BRK-0002",
    trade_id="T-1003",
    action="HOLD_FOR_ALLOCATION",
    field="allocation",
    value="X",
)


def test_render_batch_file() -> None:
    text = render_batch_file([INSTRUCTION], date(2026, 12, 22))
    assert text.splitlines() == [
        "HDR|SDC|20261222|1",
        "INS|BRK-0002|T-1003|HOLD_FOR_ALLOCATION|allocation|X",
        "TRL|1",
    ]


def test_rejects_delimiter_in_field() -> None:
    bad = INSTRUCTION.model_copy(update={"value": "a|b"})
    with pytest.raises(ValueError):
        render_batch_file([bad], date(2026, 12, 22))


def test_round_trip_via_drop_folder(tmp_path: Path) -> None:
    queue = BatchQueue(tmp_path)
    queue.add(INSTRUCTION)
    path = queue.flush(date(2026, 12, 22))
    assert path.read_text().startswith("HDR|SDC|20261222|1")
    assert queue.pending == []

    # Mock Settlement Core response
    responses = parse_response_file("RSP|BRK-0002|ACK|accepted\nRSP|BRK-0009|NAK|unknown trade\n")
    assert [(r.break_id, r.accepted) for r in responses] == [
        ("BRK-0002", True),
        ("BRK-0009", False),
    ]


def test_malformed_response_line() -> None:
    with pytest.raises(ValueError):
        parse_response_file("RSP|BRK-0002|MAYBE\n")
