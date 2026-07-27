import inspect

TOOLS = {}
TOOL_SCHEMAS = []


def tool(name: str, description: str):
    """
    Register a function as an AI tool.
    """

    def wrapper(func):

        signature = inspect.signature(func)

        properties = {}
        required = []

        for parameter in signature.parameters.values():

            if parameter.name == "self":
                continue

            properties[parameter.name] = {
                "type": "string"
            }

            if parameter.default is inspect._empty:
                required.append(parameter.name)

        schema = {
            "type": "function",
            "function": {
                "name": name,
                "description": description,
                "parameters": {
                    "type": "object",
                    "properties": properties,
                    "required": required
                }
            }
        }

        TOOLS[name] = func

        TOOL_SCHEMAS.append(schema)

        return func

    return wrapper