from pathlib import Path
import re

from core.project import project_manager


class SearchTool:

    @property
    def workspace(self):
        return project_manager.get_project()

    # ----------------------------
    # Search text
    # ----------------------------

    def search_text(self, text):

        matches = []

        for file in self.workspace.rglob("*"):

            if not file.is_file():
                continue

            try:
                content = file.read_text(
                    encoding="utf-8",
                    errors="ignore"
                )
            except Exception:
                continue

            if text.lower() in content.lower():
                matches.append(
                    str(file.relative_to(self.workspace))
                )

        if not matches:
            return "No matches found."

        return "\n".join(matches)

    # ----------------------------
    # Find TODO
    # ----------------------------

    def find_todos(self):

        results = []

        for file in self.workspace.rglob("*"):

            if not file.is_file():
                continue

            try:
                lines = file.read_text(
                    encoding="utf-8",
                    errors="ignore"
                ).splitlines()
            except Exception:
                continue

            for number, line in enumerate(lines, start=1):

                if "TODO" in line.upper():

                    results.append(
                        f"{file.relative_to(self.workspace)}:{number} - {line.strip()}"
                    )

        if not results:
            return "No TODOs found."

        return "\n".join(results)

    # ----------------------------
    # Find imports
    # ----------------------------

    def find_imports(self):

        results = []

        pattern = re.compile(
            r"^(import .+|from .+ import .+)"
        )

        for file in self.workspace.rglob("*.py"):

            try:
                lines = file.read_text(
                    encoding="utf-8",
                    errors="ignore"
                ).splitlines()
            except Exception:
                continue

            for line in lines:

                if pattern.match(line):

                    results.append(
                        f"{file.relative_to(self.workspace)} -> {line}"
                    )

        if not results:
            return "No imports found."

        return "\n".join(results)

    # ----------------------------
    # Find function
    # ----------------------------

    def find_function(self, name):

        matches = []

        pattern = re.compile(
            rf"def\s+{re.escape(name)}\s*\("
        )

        for file in self.workspace.rglob("*.py"):

            try:
                lines = file.read_text(
                    encoding="utf-8",
                    errors="ignore"
                ).splitlines()
            except Exception:
                continue

            for number, line in enumerate(lines, start=1):

                if pattern.search(line):

                    matches.append(
                        f"{file.relative_to(self.workspace)}:{number}"
                    )

        if not matches:
            return "Function not found."

        return "\n".join(matches)