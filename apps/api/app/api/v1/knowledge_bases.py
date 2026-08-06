from fastapi import APIRouter

from app.modules.knowledge.schemas import IngestResponse, IngestTextRequest, QueryRequest, QueryResponse
from app.modules.knowledge.service import knowledge_base_service

router = APIRouter()


@router.post("/{knowledge_base_id}/documents/text", response_model=IngestResponse)
async def ingest_text(knowledge_base_id: str, body: IngestTextRequest) -> IngestResponse:
    knowledge_base_service.ingest_text(knowledge_base_id, body)
    return IngestResponse(knowledge_base_id=knowledge_base_id, document_id=body.document_id)


@router.post("/{knowledge_base_id}/query", response_model=QueryResponse)
async def query_knowledge_base(knowledge_base_id: str, body: QueryRequest) -> QueryResponse:
    citations = knowledge_base_service.query(knowledge_base_id, body.query, body.top_k)
    return QueryResponse(knowledge_base_id=knowledge_base_id, citations=citations)
