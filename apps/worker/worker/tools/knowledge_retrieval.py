"""Worker-side tool adapter for the API-owned LlamaIndex knowledge service."""

import httpx

from worker.tools.policy import ToolPolicy


class KnowledgeRetrievalTool:
    name = "knowledge_retrieval"

    def __init__(self, api_base_url: str, policy: ToolPolicy) -> None:
        self.api_base_url = api_base_url.rstrip("/")
        self.policy = policy

    async def search(self, knowledge_base_id: str, query: str, top_k: int = 5) -> list[dict]:
        self.policy.assert_allowed(self.name)
        async with httpx.AsyncClient(base_url=self.api_base_url, timeout=20) as client:
            response = await client.post(
                f"/knowledge-bases/{knowledge_base_id}/query",
                json={"query": query, "top_k": top_k},
            )
            response.raise_for_status()
            return response.json()["citations"]
