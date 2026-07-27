from core.registry import TOOLS


def generate_tool_schemas():

    schemas = []

    for name, info in TOOLS.items():

        properties = {}

        required = []

        for parameter, parameter_type in info["parameters"].items():

            properties[parameter] = {
                "type": parameter_type
            }

            required.append(parameter)

        schemas.append({

            "type": "function",

            "function": {

                "name": name,

                "description": info["description"],

                "parameters": {

                    "type": "object",

                    "properties": properties,

                    "required": required

                }

            }

        })

    return schemas