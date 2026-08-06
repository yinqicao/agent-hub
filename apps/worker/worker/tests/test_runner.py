from worker.orchestration.events import InMemoryEventPublisher
from worker.orchestration.runner import RunRequest, WorkflowHarness


async def test_harness_runs_default_graph() -> None:
    events = InMemoryEventPublisher()
    result = await WorkflowHarness(events).run(
        RunRequest(task_input="Summarize the task", agent_version_id="test-agent")
    )

    assert result.status == "completed"
    assert result.result == "Execution placeholder for: Summarize the task"
    assert [event.type for event in events.events][0] == "run.started"
    assert events.events[-1].type == "run.completed"
