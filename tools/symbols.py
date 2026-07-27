import ast

from core.project import project_manager


class SymbolTool:

    def symbols(self):

        result = {}

        for file in project_manager.get_project().rglob("*.py"):

            try:

                tree = ast.parse(file.read_text())

            except:

                continue

            names = []

            for node in ast.walk(tree):

                if isinstance(node, ast.FunctionDef):
                    names.append(node.name)

                elif isinstance(node, ast.ClassDef):
                    names.append(node.name)

            result[str(file.relative_to(project_manager.get_project()))] = names

        return result