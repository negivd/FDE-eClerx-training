import json
from typing import Any

import pytest

from sdc.domain.models import TriageResult
from sdc.llm.client import BedrockConverseClient, InvalidLLMOutputError

VALID = {
    "break_type": "ssi_mismatch",
    "severity": "high",
    "missing_fields": [],
    "next_step": "lookup_and_propose",
    "confidence": 0.9,
}


class StubBedrock:
    """Stands in for boto3's bedrock-runtime client: no AWS calls in tests."""

    def __init__(self, replies: list[str]) -> None:
        self.replies = replies
        self.calls: list[dict[str, Any]] = []

    def converse(self, **kwargs: Any) -> dict[str, Any]:
        self.calls.append(kwargs)
        text = self.replies[len(self.calls) - 1]
        return {
            "output": {"message": {"content": [{"text": text}]}},
            "usage": {"inputTokens": 100, "outputTokens": 20},
        }


def test_converse_json_retries_on_invalid_output() -> None:
    stub = StubBedrock(["not json", f"Here you go: {json.dumps(VALID)}"])
    client = BedrockConverseClient("model", "us-east-1", client=stub)
    result = client.converse_json("system", "break", TriageResult)
    assert result.output.break_type == "ssi_mismatch"
    assert result.attempts == 2
    assert result.usage.input_tokens == 200


def test_converse_json_gives_up_after_retries() -> None:
    stub = StubBedrock(["{}", "{}", "{}"])
    client = BedrockConverseClient("model", "us-east-1", max_retries=2, client=stub)
    with pytest.raises(InvalidLLMOutputError):
        client.converse_json("system", "break", TriageResult)
    assert len(stub.calls) == 3
