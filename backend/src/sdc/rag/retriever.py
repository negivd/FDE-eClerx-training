"""Cited SOP retrieval (Increments 2.3, 2.4).

`LocalKeywordRetriever` is an offline baseline over `data/sample/sops/`.
`BedrockKBRetriever` is the target implementation over a Bedrock Knowledge Base.
"""

import re
from pathlib import Path
from typing import Any, Protocol

from sdc.domain.models import Citation
from sdc.rag.ingest import SOPChunk, load_sop_chunks

_TOKEN_RE = re.compile(r"[a-z0-9]+")
_STOPWORDS = frozenset(
    {"a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "has", "in", "is", "it"}
    | {"of", "on", "or", "the", "to", "with"}
)


def _tokens(text: str) -> set[str]:
    return {t for t in _TOKEN_RE.findall(text.lower()) if t not in _STOPWORDS}


class Retriever(Protocol):
    def retrieve(self, query: str, k: int = 3) -> list[Citation]: ...


class LocalKeywordRetriever:
    """Token-overlap scoring over section chunks. Good enough for tests and demos only."""

    def __init__(self, chunks: list[SOPChunk]) -> None:
        self._chunks = chunks
        self._index = [(c, _tokens(f"{c.title} {c.section} {c.text}")) for c in chunks]

    @classmethod
    def from_dir(cls, sop_dir: Path) -> "LocalKeywordRetriever":
        return cls(load_sop_chunks(sop_dir))

    def retrieve(self, query: str, k: int = 3) -> list[Citation]:
        q = _tokens(query)
        if not q:
            return []
        scored = [(len(q & toks) / len(q), chunk) for chunk, toks in self._index]
        scored = [s for s in scored if s[0] > 0]
        scored.sort(key=lambda s: s[0], reverse=True)
        return [
            Citation(doc_id=c.doc_id, section=c.section, snippet=c.text[:280], score=round(s, 3))
            for s, c in scored[:k]
        ]


class BedrockKBRetriever:
    """Bedrock Knowledge Base retrieval via `bedrock-agent-runtime.retrieve`.

    TODO(Increment 2.3): map document metadata to doc_id / section once ingestion sets it.
    """

    def __init__(self, knowledge_base_id: str, region: str, client: Any = None) -> None:
        import boto3

        self._kb_id = knowledge_base_id
        self._client = client or boto3.client("bedrock-agent-runtime", region_name=region)

    def retrieve(self, query: str, k: int = 3) -> list[Citation]:
        resp = self._client.retrieve(
            knowledgeBaseId=self._kb_id,
            retrievalQuery={"text": query},
            retrievalConfiguration={"vectorSearchConfiguration": {"numberOfResults": k}},
        )
        citations = []
        for r in resp.get("retrievalResults", []):
            meta = r.get("metadata", {})
            citations.append(
                Citation(
                    doc_id=str(meta.get("doc_id", r.get("location", {}).get("type", "kb"))),
                    section=str(meta.get("section", "")),
                    snippet=r["content"]["text"][:280],
                    score=float(r.get("score", 0.0)),
                )
            )
        return citations
