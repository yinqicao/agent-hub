"""Harness-level allowlist enforcement for worker tool invocations."""


class ToolPolicyError(PermissionError):
    pass


class ToolPolicy:
    def __init__(self, allowed_tools: set[str]) -> None:
        self.allowed_tools = allowed_tools

    def assert_allowed(self, tool_name: str) -> None:
        if tool_name not in self.allowed_tools:
            raise ToolPolicyError(f"Tool '{tool_name}' is not permitted for this run.")
