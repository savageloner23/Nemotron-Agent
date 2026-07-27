class Conversation:

    def __init__(self, system_prompt):

        self.messages = [
            {
                "role": "system",
                "content": system_prompt
            }
        ]

    def add_user(self, text):

        self.messages.append(
            {
                "role": "user",
                "content": text
            }
        )

    def add_assistant(self, text):

        self.messages.append(
            {
                "role": "assistant",
                "content": text
            }
        )

    def add_tool(self, tool_call_id, output):

        self.messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call_id,
                "content": str(output)
            }
        )

    def all(self):

        return self.messages