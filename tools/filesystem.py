from pathlib import Path
import shutil
import json

from core.project import project_manager
from tools.decorator import tool


class FileSystemTool:

    def __init__(self):

       pass


    @property
    def workspace(self):
        return project_manager.get_project()
    
    def _path(self, filename: str):

        return project_manager.get_project() / filename

    # ----------------------------
    # Read
    # ----------------------------

    def read_file(self, filename=None, path=None):

        filename = filename or path

        if filename is None:
           return "No filename provided."

        path = self._path(filename)

        if not path.exists():
           return f"{filename} does not exist."

        return path.read_text(encoding="utf-8")

    # ----------------------------
    # Write
    # ----------------------------

    def write_file(self, filename, content):

        path = self._path(filename)

        path.parent.mkdir(parents=True, exist_ok=True)

        path.write_text(content, encoding="utf-8")

        return f"Saved {filename}"

    # ----------------------------
    # Append
    # ----------------------------

    def append_file(self, filename, content):

        path = self._path(filename)

        with open(path, "a", encoding="utf-8") as f:
            f.write(content)

        return "Appended successfully."

    # ----------------------------
    # Delete
    # ----------------------------

    def delete_file(self, filename):

        path = self._path(filename)

        if not path.exists():
            return "File not found."

        path.unlink()

        return "Deleted."

    # ----------------------------
    # Exists
    # ----------------------------

    def exists(self, filename):

        return self._path(filename).exists()

    # ----------------------------
    # Rename
    # ----------------------------

    def rename_file(self, old_name, new_name):

        old = self._path(old_name)
        new = self._path(new_name)

        old.rename(new)

        return "Renamed."

    # ----------------------------
    # Copy
    # ----------------------------

    def copy_file(self, source, destination):

        shutil.copy2(
            self._path(source),
            self._path(destination)
        )

        return "Copied."

    # ----------------------------
    # Move
    # ----------------------------

    def move_file(self, source, destination):

        shutil.move(
            self._path(source),
            self._path(destination)
        )

        return "Moved."

    # ----------------------------
    # List
    # ----------------------------

    def list_files(self):

        return [
            file.name
            for file in self.workspace.iterdir()
    ]

    # ----------------------------
    # Tree
    # ----------------------------

    def tree(self):

        return [
            str(p.relative_to(project_manager.get_project()))
            for p in project_manager.get_project().rglob("*")
        ]

    # ----------------------------
    # Make Directory
    # ----------------------------

    def make_directory(self, folder):

        (project_manager.get_project() / folder).mkdir(
            parents=True,
            exist_ok=True
        )

        return "Folder created."

    # ----------------------------
    # Read JSON
    # ----------------------------

    def read_json(self, filename):

        path = self._path(filename)

        return json.loads(
            path.read_text()
        )

    # ----------------------------
    # Write JSON
    # ----------------------------

    def write_json(self, filename, data):

        path = self._path(filename)

        path.write_text(
            json.dumps(data, indent=4)
        )

        return "JSON saved."