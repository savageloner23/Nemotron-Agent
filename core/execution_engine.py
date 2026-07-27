import re

from core.status import Status
from core.verifier import Verifier
from core.retry import RetryEngine


class ExecutionEngine:

    def __init__(self, client, executor):
        self.client = client
        self.executor = executor
        self.status = Status()
        self.verifier = Verifier()
        self.retry = RetryEngine()

    def clean_text(self, text):

        if not text:
            return ""

        text = re.sub(
            r"<think>.*?</think>",
            "",
            text,
            flags=re.DOTALL
        )

        text = text.replace("<think>", "")
        text = text.replace("</think>", "")

        return text.strip()

    def run(
        self,
        messages,
        plan=None,
        workflow=None
    ):

        MAX_ITERATIONS = 8
        MAX_RETRIES = 2
        retry_count = 0

        if workflow:
            print()
            print("=" * 60)
            print("WORKFLOW")
            print("=" * 60)
            print(f"Goal      : {workflow.goal}")
            print(f"Queued    : {len(workflow.queue)}")
            print(f"Completed : {len(workflow.completed)}")
            print("=" * 60)
            print()

        # -------------------------
        # Show task plan
        # -------------------------

        if plan:

            self.status.planning()

            self.status.show_goal(
                plan["goal"]
            )

            total = len(plan["steps"])

            for i, step in enumerate(
                plan["steps"],
                start=1
            ):

                if isinstance(step, dict):
                    step_name = step.get(
                        "tool",
                        "Unknown"
                    )
                else:
                    step_name = str(step)

                self.status.show_step(
                    i,
                    total,
                    step_name
                )

            print()

        # -------------------------
        # Main agent loop
        # -------------------------
        # ---------------------------------
        # Execute planner-selected tools
        # BEFORE asking the LLM
        # ---------------------------------

        if plan:

            intent = plan.get("intent")

            if intent == "web_search":

                self.status.searching()

                result = self.executor.tools.execute(
                    "web_search",
                    {
                        "query": plan["goal"]
                    }
                )

                messages.append(
                    {
                        "role": "system",
                        "content":
                            "Internet search results:\n\n"
                            + str(result)
                    }
                )

            elif intent == "project_search":

                self.status.searching()

        for _ in range(MAX_ITERATIONS):

            try:

                self.status.thinking()

                response = self.client.chat(
                    messages
                )

                message = response.choices[0].message

            except Exception as e:

                return f"Connection error:\n{e}"

            content = self.clean_text(
                message.content or ""
            )

            tool_calls = getattr(
                message,
                "tool_calls",
                None
            )

            # -------------------------
            # Final response
            # -------------------------

            if not tool_calls:

                self.status.finished()

                return content

            # -------------------------
            # Save assistant message
            # -------------------------

            assistant_message = {
                "role": "assistant",
                "content": content,
                "tool_calls": [
                    {
                        "id": call.id,
                        "type": "function",
                        "function": {
                            "name": call.function.name,
                            "arguments": call.function.arguments,
                        },
                    }
                    for call in tool_calls
                ],
            }

            messages.append(
                assistant_message
            )

            # -------------------------
            # Status updates
            # -------------------------

            for call in tool_calls:

                tool = call.function.name

                if tool == "search_text":

                    self.status.searching()

                elif tool == "read_file":

                    self.status.reading(
                        call.function.arguments
                    )

                elif tool == "run_command":

                    self.status.running()

            # -------------------------
            # Execute tools
            # -------------------------

            results = []

            for tool_call in tool_calls:

                tool_name = tool_call.function.name

                # -------------------------
                # Read File Cache
                # -------------------------

                if (
                    workflow
                    and tool_name == "read_file"
                ):

                    try:

                        import json

                        arguments = json.loads(
                            tool_call.function.arguments or "{}"
                        )

                        filename = arguments.get(
                            "filename",
                            ""
                        )

                        if workflow.file_seen(filename):

                            print(
                                f"✓ Cached file: {filename}"
                            )

                            continue

                        workflow.remember_file(
                            filename
                        )

                    except Exception:

                        pass

                # -------------------------
                # Execute Tool
                # -------------------------

                result = self.executor.execute_tool_calls(
                    [tool_call]
                )[0]

                results.append(result)

            # -------------------------
            # Verify tool execution
            # -------------------------

            verification_messages = []

            for result in results:

                report = self.verifier.verify(
                    result["tool_name"],
                    result["result"],
                )

                verification = (
                    f"Tool: {result['tool_name']}\n\n"
                    f"Status: "
                    f"{'SUCCESS' if report['success'] else 'FAILED'}\n\n"
                    f"{report['summary']}\n\n"
                    f"{report['details']}"
                )

                verification_messages.append(verification)
                # -------------------------
                # Automatic retry
                # -------------------------

                if retry_count < MAX_RETRIES:

                    retry = self.retry.retry(

                        result["tool_name"],

                        result.get("arguments", {}),

                        report

                    )

                    if retry:

                        self.status.running()

                        retry_result = self.executor.tools.execute(

                            retry["tool"],

                            retry["arguments"]

                        )

                        retry_report = self.verifier.verify(

                            retry["tool"],

                            retry_result

                        )

                        verification_messages[-1] += (

                            "\n\n--- AUTOMATIC RETRY ---\n\n"

                            + retry_report["summary"]

                            + "\n\n"

                            + retry_report["details"]

                        )

                        retry_count += 1


            # -------------------------
            # Mark one task as complete
            # -------------------------

            # -------------------------
            # Mark one planner step complete
            # -------------------------

            print("\n========== TOOL CALLS ==========")

            for call in tool_calls:
                print("Tool:", call.function.name)
                print("Arguments:", call.function.arguments)
                print("===============================\n")

            if plan and plan.get("remaining"):
                step = plan["remaining"].pop(0)
                plan["completed"].append(step)

            # -------------------------
            # Store tool results
            # -------------------------

            for result, verification in zip(
                results,
                verification_messages,
            ):
                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": result["tool_call_id"],
                        "content": verification,
                    }
                )