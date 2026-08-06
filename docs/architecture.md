# Architecture

The system is organized as a monorepo with an API service, web application and asynchronous worker.

## Agent and knowledge runtime

LangGraph, wrapped by the Worker Harness, owns execution state, control flow and runtime events.
LlamaIndex owns knowledge-base ingestion and retrieval. The API exposes its citations to a
Worker `knowledge_retrieval` tool, which remains subject to Harness tool policy.

Development uses an in-memory LlamaIndex registry with mock embeddings. Production should
configure LlamaIndex's PostgreSQL/pgvector store through the optional `pgvector` dependency.
