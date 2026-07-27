import importlib
import pkgutil

from pathlib import Path


class PluginLoader:

    def load_plugins(self):

        plugins = {}

        package = "plugins"

        package_path = Path("plugins")

        for _, module_name, _ in pkgutil.iter_modules([str(package_path)]):

            module = importlib.import_module(
                f"{package}.{module_name}"
            )

            for item in dir(module):

                obj = getattr(module, item)

                if (
                    isinstance(obj, type)
                    and hasattr(obj, "name")
                ):

                    instance = obj()

                    plugins[instance.name] = {
                        "function": instance.execute,
                        "description": instance.description,
                        "parameters": instance.parameters,
                    }

        return plugins