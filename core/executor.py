import json


class Executor:

    def __init__(self, tool_manager):

        self.tools = tool_manager

    def execute_tool_calls(self, tool_calls):

        results = []

        for tool_call in tool_calls:

            tool_name = tool_call.function.name

            try:
                arguments = json.loads(
                    tool_call.function.arguments or "{}"
                )

            except Exception:
                arguments = {}

            result = self.tools.execute(
                tool_name,
                arguments
            )

            results.append(
                {
                    "tool_call_id": tool_call.id,
                    "tool_name": tool_name,
                    "arguments": arguments,
                    "result": result
                }
            )

        return results