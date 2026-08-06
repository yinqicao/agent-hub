"""LlamaIndex retrieval and source citation normalization."""

from llama_index.core import VectorStoreIndex

from app.core.config import settings
from app.modules.knowledge.schemas import Citation


def retrieve(index: VectorStoreIndex, query: str, top_k: int | None = None) -> list[Citation]:
    nodes = index.as_retriever(similarity_top_k=top_k or settings.knowledge_top_k).retrieve(query)
    return [
        Citation(
            document_id=node.metadata.get("document_id"),
            text=node.text,
            score=node.score,
            metadata=dict(node.metadata),
        )
        for node in nodes
    ]
