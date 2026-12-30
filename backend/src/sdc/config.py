"""Application settings, loaded from `SDC_*` environment variables or a `.env` file.

No secrets live here. AWS credentials come from the standard boto3 chain
(SageMaker execution role, AWS profile, ...), never from this file.
"""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# backend/src/sdc/config.py -> parents[3] is the repo root
REPO_ROOT = Path(__file__).resolve().parents[3]
BACKEND_ROOT = REPO_ROOT / "backend"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="SDC_", extra="ignore")

    app_name: str = "Settlement Desk Copilot"
    debug: bool = True
    host: str = "127.0.0.1"
    port: int = 8000
    cors_origins: list[str] = ["http://localhost:5173"]

    # AWS / Bedrock (Increment 1.0, 2.1, 2.3)
    aws_region: str = "us-east-1"
    bedrock_model_id: str = "anthropic.claude-sonnet-4-5"  # set the model your sandbox allows
    knowledge_base_id: str | None = None

    # Run fully offline with FakeLLM, local retriever and in-process mocks
    use_mocks: bool = True

    # Local paths
    data_dir: Path = REPO_ROOT / "data" / "sample"
    var_dir: Path = BACKEND_ROOT / "var"  # outbox + batch files written by the agent (gitignored)

    # Agent controls (Increment 2.6)
    max_agent_steps: int = 12
    min_confidence: float = 0.6


@lru_cache
def get_settings() -> Settings:
    return Settings()
