from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from sdc.agent.deps import AgentDeps
from sdc.config import get_settings
from sdc.integrations.outbox import Outbox
from sdc.integrations.settlement_batch import BatchQueue
from sdc.llm.client import FakeLLM
from sdc.main import create_app
from sdc.rag.retriever import LocalKeywordRetriever
from sdc.services.break_service import BreakRepository, BreakService, get_break_service
from sdc.tools import LookupTools


@pytest.fixture
def data_dir() -> Path:
    return get_settings().data_dir


@pytest.fixture
def tools(data_dir: Path) -> LookupTools:
    return LookupTools.from_data_dir(data_dir)


@pytest.fixture
def deps(data_dir: Path, tools: LookupTools, tmp_path: Path) -> AgentDeps:
    """Offline agent dependencies: FakeLLM, local retriever, in-memory outbox."""
    return AgentDeps(
        llm=FakeLLM(),
        retriever=LocalKeywordRetriever.from_dir(data_dir / "sops"),
        tools=tools,
        outbox=Outbox(),
        batch=BatchQueue(tmp_path / "batch"),
    )


@pytest.fixture
def repository(data_dir: Path) -> BreakRepository:
    return BreakRepository.from_data_dir(data_dir)


@pytest.fixture
def service(repository: BreakRepository, deps: AgentDeps) -> BreakService:
    return BreakService(repository, deps)


@pytest.fixture
def client(service: BreakService) -> Iterator[TestClient]:
    app = create_app()
    app.dependency_overrides[get_break_service] = lambda: service
    with TestClient(app) as c:
        yield c
