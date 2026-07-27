import json

from core.client import NemotronAgent
from core.dispatcher import Dispatcher
from core.logger import logger


class Runtime:

    def __init__(self):

        self.client = NemotronAgent()

        self.dispatcher = Dispatcher()

    def run(self, conversation):

        while True:

            response = self.client.chat(
                conversation.all()
            )

            message = response.choices[0].message

            if not getattr(message, "tool_calls", None):

                return message.content

            conversation.messages.append(message)

            for tool_call in message.tool_calls:

                name = tool_call.function.name

                arguments = json.loads(
                    tool_call.function.arguments
                )

                logger.info(
                    f"Executing {name} {arguments}"
                )

                result = self.dispatcher.execute(
                    name,
                    arguments
                )

                conversation.add_tool(
                    tool_call.id,
                    result
                )