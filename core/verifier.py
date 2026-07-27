from typing import Any


class Verifier:

    def verify(self, tool_name: str, result: Any):

        # -------------------------
        # Default response
        # -------------------------

        report = {
            "success": True,
            "summary": "",
            "details": ""
        }

        # -------------------------
        # If tool didn't return dict
        # -------------------------

        if not isinstance(result, dict):

            report["summary"] = "Tool returned text."

            report["details"] = str(result)

            return report

        # -------------------------
        # Shell commands
        # -------------------------

        if tool_name == "run_command":

            success = result.get("success", False)

            stdout = result.get("stdout", "")

            stderr = result.get("stderr", "")

            code = result.get("returncode", -1)

            report["success"] = success

            if success:

                report["summary"] = (
                    f"Command succeeded "
                    f"(exit code {code})."
                )

            else:

                report["summary"] = (
                    f"Command FAILED "
                    f"(exit code {code})."
                )

            report["details"] = (
                f"STDOUT:\n{stdout}\n\n"
                f"STDERR:\n{stderr}"
            )

            return report

        # -------------------------
        # File operations
        # -------------------------

        if tool_name in [

            "write_file",
            "append_file",
            "delete_file",
            "rename_file",
            "copy_file",
            "move_file"

        ]:

            report["success"] = True

            report["summary"] = (
                f"{tool_name} executed."
            )

            report["details"] = str(result)

            return report

        # -------------------------
        # Read operations
        # -------------------------

        report["summary"] = (
            f"{tool_name} completed."
        )

        report["details"] = str(result)

        return report