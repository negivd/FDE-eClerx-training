"""Logging with redaction. Langfuse tracing plugs in here (Increment 4.3).

Rule from the brief: account numbers never appear in logs or traces.
"""

import json
import logging
from typing import Any

from sdc.guardrails.redaction import redact


class RedactingFilter(logging.Filter):
    """Masks account-like numbers in every log record."""

    def filter(self, record: logging.LogRecord) -> bool:
        record.msg = redact(record.getMessage())
        record.args = None
        return True


def get_logger(name: str = "sdc") -> logging.Logger:
    logger = logging.getLogger(name)
    if not any(isinstance(f, RedactingFilter) for f in logger.filters):
        logger.addFilter(RedactingFilter())
    return logger


def log_event(event: str, **fields: Any) -> None:
    """Emit one structured, redacted log line.

    TODO(Increment 4.3): also send a Langfuse span with cost, latency and scores.
    """
    get_logger().info("%s %s", event, json.dumps(fields, default=str, sort_keys=True))
