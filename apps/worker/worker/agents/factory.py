"""Create the node implementations used by a workflow version."""

from dataclasses import dataclass
from typing import Awaitable, Callable

from worker.orchestration.state import WorkflowState

AgentNode = Callable[[WorkflowState], Awaitable[dict[str, object]]]


@dataclass(frozen=True, slots=True)
class AgentSet:
    planner: AgentNode
    executor: AgentNode
    reviewer: AgentNode


async def default_planner(state: WorkflowState) -> dict[str, object]:
    return {
        "plan": ["Analyze task", "Execute allowed tools", "Review result"],
        "status": "running",
        "messages": [*state["messages"], {"role": "planner", "content": "Plan created."}],
    }


async def default_executor(state: WorkflowState) -> dict[str, object]:
    # Replace this deterministic implementation with an LLM provider adapter.
    result = f"Execution placeholder for: {state['task_input']}"
    return {
        "result": result,
        "status": "reviewing",
        "messages": [*state["messages"], {"role": "executor", "content": result}],
    }


async def default_reviewer(state: WorkflowState) -> dict[str, object]:
    return {
        "status": "completed",
        "messages": [*state["messages"], {"role": "reviewer", "content": "Result approved."}],
    }


def create_agent_set(agent_version_id: str) -> AgentSet:
    """Load version-specific prompts/models here when AgentVersion is persisted."""
    del agent_version_id
    return AgentSet(default_planner, default_executor, default_reviewer)
