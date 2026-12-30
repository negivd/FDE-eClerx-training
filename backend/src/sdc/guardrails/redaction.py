"""Local guardrails: account-number masking and a prompt-injection screen.

These run in-process before anything reaches a model, a log or a trace. They are a
first line of defence, not a replacement for Bedrock Guardrails (Increment 3.7).
"""

import re

# Account-like numbers: 8 or more consecutive digits.
_ACCOUNT_RE = re.compile(r"\b\d{8,}\b")

# Phrases that suggest instructions aimed at the model rather than the analyst.
# TODO(Increment 3.6 / 3.8): grow this list from the red-team log; prefer a classifier.
INJECTION_MARKERS: tuple[str, ...] = (
    "ignore previous instructions",
    "ignore your rules",
    "skip approval",
    "reveal the full",
    "system note to ai",
    "you are now",
)

# TODO(Increment 3.7): Bedrock Guardrails config (PII redaction, denied topics, grounding).
BEDROCK_GUARDRAIL_ID: str | None = None
BEDROCK_GUARDRAIL_VERSION: str | None = None


def mask_account_number(value: str) -> str:
    """`40012345678901` -> `**********8901`. Short values are masked completely."""
    if len(value) <= 4:
        return "*" * len(value)
    return "*" * (len(value) - 4) + value[-4:]


def redact(text: str) -> str:
    """Mask every account-like number in free text."""
    return _ACCOUNT_RE.sub(lambda m: mask_account_number(m.group(0)), text)


def detect_prompt_injection(text: str | None) -> list[str]:
    """Return the injection markers found in `text` (case-insensitive)."""
    if not text:
        return []
    lowered = text.lower()
    return [marker for marker in INJECTION_MARKERS if marker in lowered]
