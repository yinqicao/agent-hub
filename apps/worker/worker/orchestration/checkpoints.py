"""LangGraph checkpoint configuration.

MemorySaver is intentionally the local default. Replace it with a durable
Postgres-backed saver before running production workloads.
"""

from typing import Any

from langgraph.checkpoint.memory import MemorySaver


def create_checkpointer() -> Any:
    return MemorySaver()


def run_config(run_id: str) -> dict[str, dict[str, str]]:
    """Keep every graph execution resumable under its stable Run ID."""
    return {"configurable": {"thread_id": run_id}}
