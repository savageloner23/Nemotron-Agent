class HelloPlugin:

    name = "hello_plugin"

    description = "Simple test plugin"

    parameters = {}

    def execute(self):
        return "Hello from the plugin system!"