"""Everything the nodes need from the outside world, injected so tests can swap fakes in."""

from dataclasses import dataclass, field
from pathlib import Path

from sdc.config import Settings
from sdc.integrations.outbox import Outbox
from sdc.integrations.settlement_batch import BatchQueue
from sdc.llm.client import BedrockConverseClient, FakeLLM, LLMClient
from sdc.rag.retriever import BedrockKBRetriever, LocalKeywordRetriever, Retriever
from sdc.tools import LookupTools


@dataclass
class AgentDeps:
    llm: LLMClient
    retriever: Retriever
    tools: LookupTools
    outbox: Outbox = field(default_factory=Outbox)
    batch: BatchQueue = field(default_factory=lambda: BatchQueue(Path("var/batch")))
    max_steps: int = 12
    min_confidence: float = 0.6

    @classmethod
    def from_settings(cls, settings: Settings) -> "AgentDeps":
        data = settings.data_dir
        llm: LLMClient
        retriever: Retriever
        if settings.use_mocks:
            llm, retriever = FakeLLM(), LocalKeywordRetriever.from_dir(data / "sops")
        else:
            llm = BedrockConverseClient(settings.bedrock_model_id, settings.aws_region)
            if not settings.knowledge_base_id:
                raise ValueError("SDC_KNOWLEDGE_BASE_ID is required when SDC_USE_MOCKS=false")
            retriever = BedrockKBRetriever(settings.knowledge_base_id, settings.aws_region)
        return cls(
            llm=llm,
            retriever=retriever,
            tools=LookupTools.from_data_dir(data),
            outbox=Outbox(settings.var_dir / "outbox"),
            batch=BatchQueue(settings.var_dir / "batch"),
            max_steps=settings.max_agent_steps,
            min_confidence=settings.min_confidence,
        )
