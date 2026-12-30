"""SOP ingestion: split Markdown SOPs into section chunks with citation metadata.

TODO(Increment 2.3): upload SOPs to S3 and sync a Bedrock Knowledge Base data source.
Keep the doc_id / section metadata so KB answers can cite document and section.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class SOPChunk:
    doc_id: str  # e.g. "SOP-001"
    title: str
    section: str
    text: str


def chunk_markdown(doc_id: str, markdown: str) -> list[SOPChunk]:
    """One chunk per `## ` section. The `# ` heading is the document title."""
    title = doc_id
    chunks: list[SOPChunk] = []
    section: str | None = None
    lines: list[str] = []

    def flush() -> None:
        if section is not None and any(line.strip() for line in lines):
            chunks.append(SOPChunk(doc_id, title, section, "\n".join(lines).strip()))

    for line in markdown.splitlines():
        if line.startswith("# "):
            title = line[2:].strip()
        elif line.startswith("## "):
            flush()
            section, lines = line[3:].strip(), []
        elif section is not None:
            lines.append(line)
    flush()
    return chunks


def load_sop_chunks(sop_dir: Path) -> list[SOPChunk]:
    chunks: list[SOPChunk] = []
    for path in sorted(sop_dir.glob("*.md")):
        doc_id = "-".join(path.stem.split("-")[:2])  # SOP-001-ssi-mismatch -> SOP-001
        chunks.extend(chunk_markdown(doc_id, path.read_text()))
    return chunks
