import subprocess
from pathlib import Path

from core.project import project_manager
class ShellTool:

    def __init__(self):

        pass

    def run_command(self, command):

        try:

            result = subprocess.run(

                command,

                shell=True,

                cwd=project_manager.get_project(),

                capture_output=True,

                text=True

            )

            return {
                "success": result.returncode == 0,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "returncode": result.returncode
            }

        except Exception as e:

            return {
                "success": False,
                "stdout": "",
                "stderr": str(e),
                "returncode": -1
            }