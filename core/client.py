from openai import OpenAI

from core.config import settings
from core.schema_generator import generate_tool_schemas


class NemotronAgent:

    def __init__(self):

        self.client = OpenAI(
            api_key=settings.api_key,
            base_url=settings.base_url,
            timeout=120
        )

    def chat(self, messages):

        clean_messages = []

        for message in messages:

            clean = {
                "role": message["role"],
                "content": message.get("content", "")
            }

            # Preserve assistant tool calls
            if (
                message["role"] == "assistant"
                and "tool_calls" in message
            ):
                clean["tool_calls"] = message["tool_calls"]

            # Preserve tool responses
            if (
                message["role"] == "tool"
                and "tool_call_id" in message
            ):
                clean["tool_call_id"] = message["tool_call_id"]

            clean_messages.append(clean)

        return self.client.chat.completions.create(

            model=settings.model,

            messages=clean_messages,

            tools=generate_tool_schemas(),

            tool_choice="auto",

            temperature=settings.temperature,

            top_p=settings.top_p,

            max_tokens=settings.max_tokens,

            extra_body={
                "chat_template_kwargs": {
                    "enable_thinking": settings.enable_thinking
                },
                "reasoning_budget": settings.reasoning_budget
            }

        )