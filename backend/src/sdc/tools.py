"""Read-only lookup tools shared by the agent and the MCP servers (Increments 2.2, 2.7).

Tool outputs are what the model sees, so confidential SSI account numbers are masked
here: the full number never reaches a prompt, a log or a trace.
"""

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from sdc.guardrails.redaction import mask_account_number
from sdc.mocks.stores import SSIStore, TradeStore


@dataclass
class LookupTools:
    trades: TradeStore
    ssis: SSIStore

    @classmethod
    def from_data_dir(cls, data_dir: Path) -> "LookupTools":
        return cls(
            trades=TradeStore.from_csv(data_dir / "trades.csv"),
            ssis=SSIStore.from_csv(data_dir / "ssi.csv"),
        )

    def get_trade(self, trade_id: str) -> dict[str, Any] | None:
        """Booked trade from trade capture, or None if the id is unknown."""
        trade = self.trades.get(trade_id)
        return trade.model_dump(mode="json") if trade else None

    def get_ssi(self, counterparty_id: str) -> dict[str, Any] | None:
        """Reference SSI for a counterparty with the account number masked to the last 4 digits."""
        ssi = self.ssis.get(counterparty_id)
        if ssi is None:
            return None
        data = ssi.model_dump(mode="json")
        data["account_number"] = mask_account_number(ssi.account_number)
        data["account_last4"] = ssi.account_number[-4:]
        return data
