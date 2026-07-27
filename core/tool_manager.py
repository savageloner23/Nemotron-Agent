from core.registry import TOOLS
from core.logger import logger


class ToolManager:

    def execute(self, tool_name: str, arguments=None):

        if arguments is None:
            arguments = {}

        tool = TOOLS.get(tool_name)

        if tool is None:
            logger.error(f"Unknown tool: {tool_name}")
            return f"Unknown tool: {tool_name}"

        try:

            logger.info(
                f"Executing {tool_name} with {arguments}"
            )

            result = tool["function"](**arguments)

            logger.info(
                f"{tool_name} completed."
            )

            return result

        except Exception as e:

            logger.exception(e)

            return f"Tool Error: {e}"