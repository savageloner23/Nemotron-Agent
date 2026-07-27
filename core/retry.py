class RetryEngine:

    def retry(self, tool_name, arguments, report):

        """
        Decide whether a failed tool should be retried.
        """

        if report["success"]:
            return None

        if tool_name != "run_command":
            return None

        command = arguments.get("command", "")

        stderr = report["details"].lower()

        # -------------------------
        # pip fallback
        # -------------------------

        if command.startswith("pip "):

            return {
                "tool": "run_command",
                "arguments": {
                    "command":
                        command.replace(
                            "pip",
                            "python -m pip",
                            1
                        )
                }
            }

        # -------------------------
        # python fallback
        # -------------------------

        if (
            "python is not recognized"
            in stderr
        ):

            return {
                "tool": "run_command",
                "arguments": {
                    "command":
                        command.replace(
                            "python",
                            "py",
                            1
                        )
                }
            }

        # -------------------------
        # git fallback
        # -------------------------

        if (
            "git is not recognized"
            in stderr
        ):

            return {
                "tool": "run_command",
                "arguments": {
                    "command":
                        "where git && " + command
                }
            }

        return None