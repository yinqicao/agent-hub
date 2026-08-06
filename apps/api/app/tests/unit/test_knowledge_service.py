from app.modules.knowledge.schemas import IngestTextRequest
from app.modules.knowledge.service import KnowledgeBaseService


def test_ingest_and_retrieve_text() -> None:
    service = KnowledgeBaseService()
    service.ingest_text(
        "test-kb",
        IngestTextRequest(document_id="doc-1", text="Agent Hub uses LangGraph for orchestration."),
    )

    citations = service.query("test-kb", "Which framework performs orchestration?")

    assert len(citations) == 1
    assert citations[0].document_id == "doc-1"
