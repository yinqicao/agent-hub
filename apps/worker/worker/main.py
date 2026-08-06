import asyncio

from worker.orchestration.events import InMemoryEventPublisher
from worker.orchestration.runner import RunRequest, WorkflowHarness


async def main() -> None:
    """Local harness smoke entry point; queue consumers call ``WorkflowHarness.run``."""
    publisher = InMemoryEventPublisher()
    result = await WorkflowHarness(publisher).run(
        RunRequest(task_input="Worker startup smoke test", agent_version_id="local")
    )
    print(result)


if __name__ == "__main__":
    asyncio.run(main())
