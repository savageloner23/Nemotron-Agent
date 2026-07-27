from pathlib import Path


class ProjectManager:

    def __init__(self):

        self.current_project = Path.cwd().resolve()

    def set_project(self, path):

        project = Path(path).expanduser().resolve()

        if not project.exists():
            return False, "Project does not exist."

        if not project.is_dir():
            return False, "Path is not a directory."

        self.current_project = project

        return True, str(project)

    def get_project(self):

        return self.current_project


project_manager = ProjectManager()