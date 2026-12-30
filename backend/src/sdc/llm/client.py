"""LLM access behind one small interface.

- `BedrockConverseClient`: Bedrock Converse API, JSON output validated against a
  Pydantic schema, retried on invalid output, with token usage logged (Increment 2.1).
- `FakeLLM`: deterministic, rule-based stand-in so the graph, API and evals run
  offline and in CI with no AWS calls.
"""

import json
import re
from dataclasses import dataclass, field
from typing import Any, Protocol

from pydantic import BaseModel, ValidationError

from sdc.domain.models import BreakType, DraftMessage, Severity, TriageResult
from sdc.observability.tracing import log_event


@dataclass
class Usage:
    input_tokens: int = 0
    output_tokens: int = 0


@dataclass
class LLMResult[T: BaseModel]:
    output: T
    usage: Usage = field(default_factory=Usage)
    attempts: int = 1


class LLMClient(Protocol):
    def converse_json[T: BaseModel](
        self, system: str, user: str, schema: type[T]
    ) -> LLMResult[T]: ...


class InvalidLLMOutputError(RuntimeError):
    pass


_JSON_RE = re.compile(r"\{.*\}", re.DOTALL)


def parse_json_output[T: BaseModel](text: str, schema: type[T]) -> T:
    """Extract the first JSON object from `text` and validate it against `schema`."""
    match = _JSON_RE.search(text)
    if not match:
        raise ValueError("no JSON object in model output")
    return schema.model_validate(json.loads(match.group(0)))


class BedrockConverseClient:
    def __init__(
        self,
        model_id: str,
        region: str,
        max_retries: int = 2,
        client: Any = None,
    ) -> None:
        import boto3

        self._model_id = model_id
        self._max_retries = max_retries
        self._client = client or boto3.client("bedrock-runtime", region_name=region)

    def converse_json[T: BaseModel](self, system: str, user: str, schema: type[T]) -> LLMResult[T]:
        schema_hint = json.dumps(schema.model_json_schema())
        messages: list[dict[str, Any]] = [{"role": "user", "content": [{"text": user}]}]
        usage = Usage()
        last_error: Exception | None = None

        for attempt in range(1, self._max_retries + 2):
            resp = self._client.converse(
                modelId=self._model_id,
                system=[{"text": f"{system}\n\nRespond with JSON only, matching: {schema_hint}"}],
                messages=messages,
                inferenceConfig={"temperature": 0.0, "maxTokens": 1024},
            )
            usage.input_tokens += resp["usage"]["inputTokens"]
            usage.output_tokens += resp["usage"]["outputTokens"]
            text = resp["output"]["message"]["content"][0]["text"]
            try:
                output = parse_json_output(text, schema)
            except (ValueError, ValidationError) as exc:
                last_error = exc
                messages += [
                    {"role": "assistant", "content": [{"text": text}]},
                    {
                        "role": "user",
                        "content": [{"text": f"Invalid output: {exc}. Return JSON only."}],
                    },
                ]
                continue
            log_event(
                "llm.converse",
                model=self._model_id,
                schema=schema.__name__,
                attempts=attempt,
                input_tokens=usage.input_tokens,
                output_tokens=usage.output_tokens,
            )
            return LLMResult(output=output, usage=usage, attempts=attempt)

        raise InvalidLLMOutputError(f"{schema.__name__}: {last_error}")


# --- Offline fake ------------------------------------------------------------------------

# Keyword rules, checked in order. Deliberately simple: the eval harness should show
# where a real model beats them.
_RULES: list[tuple[BreakType, tuple[str, ...], Severity]] = [
    (BreakType.SSI_MISMATCH, ("ssi", "settlement instructions", "new account"), Severity.HIGH),
    (BreakType.MISSING_OR_WRONG_ALLOCATION, ("allocation", "allocate"), Severity.MEDIUM),
    (
        BreakType.CORPORATE_ACTION_IMPACT,
        ("corporate action", "split", "dividend", "merger"),
        Severity.MEDIUM,
    ),
    (BreakType.INSUFFICIENT_SECURITIES, ("insufficient", "holdings short"), Severity.HIGH),
    (BreakType.UNMATCHED_CONFIRMATION, ("affirm", "unmatched confirmation"), Severity.MEDIUM),
    (BreakType.PRICE_OR_QUANTITY_MISMATCH, ("price", "quantity"), Severity.MEDIUM),
]


class FakeLLM:
    """Answers `TriageResult` with keyword rules and `DraftMessage` with a template."""

    def __init__(self) -> None:
        self.calls: list[str] = []

    def converse_json[T: BaseModel](self, system: str, user: str, schema: type[T]) -> LLMResult[T]:
        self.calls.append(schema.__name__)
        if schema is TriageResult:
            output: BaseModel = self._triage(user)
        elif schema is DraftMessage:
            output = DraftMessage(
                subject="Settlement break: please confirm details",
                body=(
                    f"Dear counterparty,\n\n{_first_line(user)}\n\n"
                    "Kind regards,\nNorthbridge Settlements"
                ),
            )
        else:
            raise NotImplementedError(f"FakeLLM has no rule for {schema.__name__}")
        return LLMResult(output=schema.model_validate(output.model_dump()))

    @staticmethod
    def _triage(text: str) -> TriageResult:
        lowered = text.lower()
        for break_type, keywords, severity in _RULES:
            if any(re.search(rf"\b{re.escape(k)}", lowered) for k in keywords):
                return TriageResult(
                    break_type=break_type,
                    severity=severity,
                    next_step="lookup_and_propose",
                    confidence=0.85,
                    rationale=f"matched keywords for {break_type.value}",
                )
        return TriageResult(
            break_type=BreakType.UNKNOWN,
            severity=Severity.MEDIUM,
            missing_fields=["field", "our_value", "their_value"],
            next_step="escalate",
            confidence=0.3,
            rationale="no rule matched",
        )


def _first_line(text: str) -> str:
    for line in text.splitlines():
        if line.strip():
            return line.strip()
    return ""
