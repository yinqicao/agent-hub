# API

The API is versioned under `/api/v1`.

## Knowledge bases

- `POST /knowledge-bases/{knowledge_base_id}/documents/text` indexes a text document with LlamaIndex.
- `POST /knowledge-bases/{knowledge_base_id}/query` retrieves citations from that knowledge base.

The initial development backend is in-memory. Configure the optional LlamaIndex pgvector
adapter before relying on knowledge-base persistence across API restarts.
