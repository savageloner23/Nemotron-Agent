from core.project import project_manager


class ProjectTool:

    def open_project(self, path):

        success, message = project_manager.set_project(path)

        return {
            "success": success,
            "project": message
        }

    def current_project(self):

        return str(
            project_manager.get_project()
        )