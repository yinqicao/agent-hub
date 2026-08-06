"""The Agent Harness: run lifecycle, LangGraph orchestration and event bridging."""

from dataclasses import dataclass, field
from typing import Any
from uuid import uuid4

from langgraph.graph import END, START, StateGraph

from worker.agents.factory import AgentSet, create_agent_set
from worker.orchestration.checkpoints import create_checkpointer, run_config
from worker.orchestration.events import EventPublisher, RunEvent
from worker.orchestration.state import WorkflowState
from worker.tools.policy import ToolPolicy


@dataclass(frozen=True, slots=True)
class RunRequest:
    task_input: str
    agent_version_id: str
    run_id: str = field(default_factory=lambda: str(uuid4()))
    metadata: dict[str, Any] = field(default_factory=dict)
    allowed_tools: set[str] = field(default_factory=set)


@dataclass(frozen=True, slots=True)
class RunResult:
    run_id: str
    status: str
    result: str | None
    error: str | None


def build_workflow(agents: AgentSet):
    """Build the small, versionable graph used by the default worker."""
    builder = StateGraph(WorkflowState)
    builder.add_node("planner", agents.planner)
    builder.add_node("executor", agents.executor)
    builder.add_node("reviewer", agents.reviewer)
    builder.add_edge(START, "planner")
    builder.add_edge("planner", "executor")
    builder.add_edge("executor", "reviewer")
    builder.add_edge("reviewer", END)
    return builder.compile(checkpointer=create_checkpointer())


class WorkflowHarness:
    """A narrow execution boundary around LangGraph.

    It owns run identity, tool policy, lifecycle events and failure reporting;
    LangGraph owns state transitions and node orchestration.
    """

    def __init__(self, event_publisher: EventPublisher) -> None:
        self.event_publisher = event_publisher

    async def run(self, request: RunRequest) -> RunResult:
        policy = ToolPolicy(request.allowed_tools)
        # Kept in the request context so future tool nodes must use this policy.
        metadata = {**request.metadata, "allowed_tools": sorted(policy.allowed_tools)}
        state: WorkflowState = {
            "run_id": request.run_id,
            "task_input": request.task_input,
            "agent_version_id": request.agent_version_id,
            "messages": [],
            "plan": [],
            "result": None,
            "status": "queued",
            "error": None,
            "metadata": metadata,
        }
        graph = build_workflow(create_agent_set(request.agent_version_id))
        config = run_config(request.run_id)
        await self._emit(request.run_id, "run.started", {"agent_version_id": request.agent_version_id})

        try:
            async for chunk in graph.astream(state, config=config, stream_mode="updates", version="v2"):
                await self._emit(request.run_id, "graph.update", self._event_data(chunk))

            snapshot = graph.get_state(config)
            final = snapshot.values
            await self._emit(request.run_id, "run.completed", {"result": final.get("result")})
            return RunResult(request.run_id, final["status"], final.get("result"), final.get("error"))
        except Exception as exc:
            await self._emit(request.run_id, "run.failed", {"error": str(exc)})
            return RunResult(request.run_id, "failed", None, str(exc))

    async def _emit(self, run_id: str, event_type: str, data: dict[str, Any]) -> None:
        await self.event_publisher.publish(RunEvent.create(run_id, event_type, data))

    @staticmethod
    def _event_data(chunk: Any) -> dict[str, Any]:
        if isinstance(chunk, dict):
            return {"type": chunk.get("type", "update"), "data": chunk.get("data", {})}
        return {"type": "update", "data": {"value": str(chunk)}}
