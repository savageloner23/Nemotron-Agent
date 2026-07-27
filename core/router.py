import re


class Router:

    def route(self, prompt: str):

        prompt = prompt.strip()

        patterns = [

            (
                r"^run command[: ]+(.+)$",
                "run_command",
                ["command"]
            ),

            (
                r"^open project[: ]+(.+)$",
                "open_project",
                ["path"]
            ),

            (
                r"^current project$",
                "current_project",
                []
            ),

            (
                r"^list files$",
                "list_files",
                []
            ),

            (
                r"^tree$",
                "tree",
                []
            ),

           (
    r"^search web[: ]+(.+)$",
    "web_search",
    ["query"]
),

(
    r"^search[: ]+(.+)$",
    "search_text",
    ["text"]
),

            (
                r"^find todos$",
                "find_todos",
                []
            ),

            (
                r"^find imports$",
                "find_imports",
                []
            ),

            (
                r"^find function[: ]+(.+)$",
                "find_function",
                ["name"]
            ),

            (
                r"^remember[: ]+(.+?)=(.+)$",
                "remember",
                ["key", "value"]
            ),

            (
                r"^recall[: ]+(.+)$",
                "recall",
                ["key"]
            ),

            (
                r"^clear memory$",
                "clear_memory",
                []
            )

        ]

        for pattern, tool, args in patterns:

            match = re.match(
                pattern,
                prompt,
                flags=re.IGNORECASE
            )

            if not match:
                continue

            values = match.groups()

            arguments = {}

            for name, value in zip(args, values):
                arguments[name] = value.strip()

            return {
                "local": True,
                "tool": tool,
                "arguments": arguments
            }

        return {
            "local": False
        }