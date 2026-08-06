"""DTOs for LlamaIndex-backed knowledge base ingestion and retrieval."""

from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class IngestTextRequest(BaseModel):
    document_id: str = Field(default_factory=lambda: str(uuid4()))
    text: str = Field(min_length=1)
    metadata: dict[str, Any] = Field(default_factory=dict)


class IngestResponse(BaseModel):
    knowledge_base_id: str
    document_id: str
    status: str = "indexed"


class QueryRequest(BaseModel):
    query: str = Field(min_length=1)
    top_k: int | None = Field(default=None, ge=1, le=20)


class Citation(BaseModel):
    document_id: str | None
    text: str
    score: float | None
    metadata: dict[str, Any]


class QueryResponse(BaseModel):
    knowledge_base_id: str
    citations: list[Citation]
