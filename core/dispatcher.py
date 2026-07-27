from core.registry import TOOLS


class Dispatcher:

    def execute(self, tool_name: str, arguments: dict):

        if tool_name not in TOOLS:

            return f"Unknown tool '{tool_name}'"

        try:

            function = TOOLS[tool_name]

            return function(**arguments)

        except Exception as e:

            return f"Tool Error: {e}"