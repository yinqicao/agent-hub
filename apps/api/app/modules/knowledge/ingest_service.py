"""LlamaIndex document ingestion with a development-safe embedding default."""

from llama_index.core import Document, VectorStoreIndex
from llama_index.core.embeddings import MockEmbedding

from app.core.config import settings


def create_embedding_model():
    """Use OpenAI embeddings when configured; otherwise keep local development runnable."""
    if settings.openai_api_key:
        from llama_index.embeddings.openai import OpenAIEmbedding

        return OpenAIEmbedding(model=settings.knowledge_embedding_model)
    return MockEmbedding(embed_dim=384)


def build_index(document: Document) -> VectorStoreIndex:
    return VectorStoreIndex.from_documents([document], embed_model=create_embedding_model())


def insert_document(index: VectorStoreIndex, document: Document) -> None:
    index.insert(document)
