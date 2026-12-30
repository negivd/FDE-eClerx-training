from pathlib import Path

from sdc.rag.ingest import chunk_markdown, load_sop_chunks
from sdc.rag.retriever import LocalKeywordRetriever


def test_chunk_markdown_by_section() -> None:
    chunks = chunk_markdown("SOP-9", "# Title\n\n## Scope\nA\n\n## Steps\nB\n")
    assert [(c.title, c.section, c.text) for c in chunks] == [
        ("Title", "Scope", "A"),
        ("Title", "Steps", "B"),
    ]


def test_load_sops_has_citation_metadata(data_dir: Path) -> None:
    chunks = load_sop_chunks(data_dir / "sops")
    assert {c.doc_id for c in chunks} == {"SOP-001", "SOP-002", "SOP-003"}


def test_retrieve_cites_relevant_sop(data_dir: Path) -> None:
    retriever = LocalKeywordRetriever.from_dir(data_dir / "sops")
    hits = retriever.retrieve("ssi mismatch standing settlement instructions account")
    assert hits[0].doc_id == "SOP-001"
    assert hits[0].section
    assert retriever.retrieve("") == []
