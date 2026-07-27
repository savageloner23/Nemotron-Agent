from pathlib import Path

from core.project import project_manager


class EditorTool:

    @property
    def workspace(self):
        return project_manager.get_project()

    def replace_text(self, filename, old, new):

        file = self.workspace / filename

        if not file.exists():
            return "File not found."

        text = file.read_text(
            encoding="utf-8",
            errors="ignore"
        )

        if old not in text:
            return "Target text not found."

        text = text.replace(old, new)

        file.write_text(
            text,
            encoding="utf-8"
        )

        return "Replacement complete."

    def insert_after(self, filename, target, content):

        file = self.workspace / filename

        if not file.exists():
            return "File not found."

        text = file.read_text(
            encoding="utf-8",
            errors="ignore"
        )

        if target not in text:
            return "Target text not found."

        text = text.replace(
            target,
            target + "\n" + content
        )

        file.write_text(
            text,
            encoding="utf-8"
        )

        return "Inserted."

    def delete_text(self, filename, target):

        file = self.workspace / filename

        if not file.exists():
            return "File not found."

        text = file.read_text(
            encoding="utf-8",
            errors="ignore"
        )

        text = text.replace(target, "")

        file.write_text(
            text,
            encoding="utf-8"
        )

        return "Deleted."