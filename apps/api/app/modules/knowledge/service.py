"""Application service for the initial LlamaIndex-backed knowledge base."""

from llama_index.core import Document, VectorStoreIndex

from app.modules.knowledge.ingest_service import build_index, insert_document
from app.modules.knowledge.retrieval_service import retrieve
from app.modules.knowledge.schemas import Citation, IngestTextRequest


class KnowledgeBaseService:
    """In-memory registry for development; replace the index backend with pgvector in production."""

    def __init__(self) -> None:
        self._indexes: dict[str, VectorStoreIndex] = {}

    def ingest_text(self, knowledge_base_id: str, request: IngestTextRequest) -> None:
        document = Document(text=request.text, metadata={**request.metadata, "document_id": request.document_id})
        index = self._indexes.get(knowledge_base_id)
        if index is None:
            self._indexes[knowledge_base_id] = build_index(document)
        else:
            insert_document(index, document)

    def query(self, knowledge_base_id: str, query: str, top_k: int | None = None) -> list[Citation]:
        index = self._indexes.get(knowledge_base_id)
        if index is None:
            return []
        return retrieve(index, query, top_k)


knowledge_base_service = KnowledgeBaseService()
