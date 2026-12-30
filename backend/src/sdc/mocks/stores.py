"""In-process, read-only stand-ins for the mock trade capture and SSI REST apps.

The data pack ships two small REST apps (Appendix B). Until they are running in the
sandbox, these stores read the same CSVs from `data/sample/`. The MCP servers and the
agent's tools go through these classes, so swapping in an HTTP client later is a
one-place change (TODO Increment 2.7).
"""

import csv
from pathlib import Path

from sdc.domain.models import SSI, Trade


class TradeStore:
    def __init__(self, trades: dict[str, Trade]) -> None:
        self._trades = trades

    @classmethod
    def from_csv(cls, path: Path) -> "TradeStore":
        with path.open(newline="") as f:
            rows = [Trade.model_validate(r) for r in csv.DictReader(f)]
        return cls({t.trade_id: t for t in rows})

    def get(self, trade_id: str) -> Trade | None:
        return self._trades.get(trade_id)


class SSIStore:
    def __init__(self, ssis: dict[str, SSI]) -> None:
        self._ssis = ssis

    @classmethod
    def from_csv(cls, path: Path) -> "SSIStore":
        with path.open(newline="") as f:
            rows = [SSI.model_validate(r) for r in csv.DictReader(f)]
        return cls({s.counterparty_id: s for s in rows})

    def get(self, counterparty_id: str) -> SSI | None:
        return self._ssis.get(counterparty_id)
