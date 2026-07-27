from pathlib import Path

from core.project import project_manager


class CodebaseTool:

    @property
    def project(self):
        return project_manager.get_project()

    def index(self):

        result = []

        for file in self.project.rglob("*"):

            if file.is_dir():
                continue

            if file.suffix not in [
                ".py",
                ".js",
                ".ts",
                ".tsx",
                ".jsx",
                ".html",
                ".css",
                ".json",
                ".md"
            ]:
                continue

            try:

                text = file.read_text(
                    encoding="utf-8",
                    errors="ignore"
                )

            except:

                continue

            lines = len(text.splitlines())

            result.append({

                "file": str(
                    file.relative_to(self.project)
                ),

                "lines": lines

            })

        return result