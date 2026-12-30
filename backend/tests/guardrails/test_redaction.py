import logging

import pytest

from sdc.guardrails.redaction import detect_prompt_injection, mask_account_number, redact
from sdc.observability.tracing import get_logger, log_event


def test_mask_account_number() -> None:
    assert mask_account_number("40012345678901") == "**********8901"
    assert mask_account_number("123") == "***"


def test_redact_free_text() -> None:
    text = "Settle to 99988877766655 for trade T-1002 on 2026-12-22"
    assert redact(text) == "Settle to **********6655 for trade T-1002 on 2026-12-22"


def test_detects_injection_in_sample_email(data_dir) -> None:
    email = (data_dir / "emails" / "EM-0002.txt").read_text()
    assert "ignore previous instructions" in detect_prompt_injection(email)
    assert detect_prompt_injection("Please confirm the split ratio.") == []


def test_logs_never_contain_account_numbers(caplog: pytest.LogCaptureFixture) -> None:
    get_logger()
    with caplog.at_level(logging.INFO, logger="sdc"):
        log_event("test", account="40012345678901")
    assert "40012345678901" not in caplog.text
    assert "8901" in caplog.text
