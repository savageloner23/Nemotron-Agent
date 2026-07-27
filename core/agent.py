from core.client import NemotronAgent
from core.tool_manager import ToolManager
from core.router import Router
from core.executor import Executor
from core.execution_engine import ExecutionEngine
from core.planner import Planner
from core.memory import Memory
from core.workflow import Workflow


class Agent:

    def __init__(self):

        self.client = NemotronAgent()

        self.tools = ToolManager()

        self.executor = Executor(self.tools)

        self.router = Router()

        self.planner = Planner()

        self.memory = Memory()

        self.workflow = Workflow()

        self.engine = ExecutionEngine(
            self.client,
            self.executor
        )

    def run(self, messages):

        user_message = messages[-1]["content"]

        # -----------------------
        # Save conversation history
        # -----------------------

        self.memory.add_history(
            "user",
            user_message
        )

        # -----------------------
        # Inject remembered facts
        # -----------------------

        facts = self.memory.load_facts()

        if facts:

            memory_text = "\n".join(
                f"{k}: {v}"
                for k, v in facts.items()
            )

            messages.insert(
                1,
                {
                    "role": "system",
                    "content":
                        "Known facts about the user:\n\n"
                        + memory_text
                }
            )

        # -----------------------
        # Learn user facts
        # -----------------------

        lower = user_message.lower()

        if "my name is" in lower:

            name = user_message[
                lower.index("my name is") + len("my name is"):
            ].strip()

            self.memory.remember(
                "name",
                name
            )

        if "i live in" in lower:

            location = user_message[
                lower.index("i live in") + len("i live in"):
            ].strip()

            self.memory.remember(
                "location",
                location
            )

        if "i like" in lower:

            like = user_message[
                lower.index("i like") + len("i like"):
            ].strip()

            self.memory.remember(
                "likes",
                like
            )

        # -----------------------
        # Local command routing
        # -----------------------

        decision = self.router.route(user_message)

        if decision["local"]:

            result = self.tools.execute(
                decision["tool"],
                decision["arguments"]
            )

            self.memory.add_history(
                "assistant",
                str(result)
            )

            return result

        # -----------------------
        # Planning
        # -----------------------

        plan = self.planner.create_plan(
            user_message
        )

        # -----------------------
        # Start workflow
        # -----------------------

        self.workflow.start(
            plan["goal"]
        )

        for step in plan["steps"]:

            self.workflow.add(step)

        # -----------------------
        # Execute
        # -----------------------

        answer = self.engine.run(
            messages,
            plan,
            self.workflow
        )

        # -----------------------
        # Save history
        # -----------------------

        self.memory.add_history(
            "assistant",
            str(answer)
        )

        return answer