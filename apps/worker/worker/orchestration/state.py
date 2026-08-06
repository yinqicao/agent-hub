"""State shared by all nodes in a single LangGraph workflow run."""

from typing import Any, Literal, TypedDict


class WorkflowState(TypedDict):
    """Persisted state; keep values as data rather than presentation strings."""

    run_id: str
    task_input: str
    agent_version_id: str
    messages: list[dict[str, str]]
    plan: list[str]
    result: str | None
    status: Literal["queued", "running", "reviewing", "completed", "failed"]
    error: str | None
    metadata: dict[str, Any]
