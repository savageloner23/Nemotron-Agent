class Planner:

    def create_plan(self, task):

        task = task.strip()

        plan = {
            "goal": task,
            "intent": "general_chat",
            "steps": [],
            "completed": [],
            "remaining": [],   
        }

        lower = task.lower()

        # -------------------------
        # Web Search
        # -------------------------

        web_keywords = [

            "latest",
            "today",
            "documentation",
            "docs",
            "api",
            "github",
            "stackoverflow",
            "internet",
            "online",
            "search web",
            "news"

        ]

        # -------------------------
        # Local Search
        # -------------------------

        local_keywords = [

            "search",
            "find",
            "imports",
            "todo",
            "function",
            "symbol"

        ]

        # -------------------------
        # Read File
        # -------------------------

        if lower.startswith("read"):

            plan["intent"] = "read_file"

            self.add_step(
                plan,
                "Read requested file"
            )

            return plan

        # -------------------------
        # Run Command
        # -------------------------

        if lower.startswith("run command"):

            plan["intent"] = "run_command"

            self.add_step(
                plan,
                "Execute terminal command"
            )

            return plan

        # -------------------------
        # Web Search
        # -------------------------

        if any(word in lower for word in web_keywords):

            plan["intent"] = "web_search"

            self.add_step(
                plan,
                "Search the internet"
            )

            self.add_step(
                plan,
                "Read results"
            )

            self.add_step(
                plan,
                "Generate answer"
            )

            return plan

        # -------------------------
        # Project Search
        # -------------------------

        if any(word in lower for word in local_keywords):

            plan["intent"] = "project_search"

            self.add_step(
                plan,
                "Search project"
            )

            self.add_step(
                plan,
                "Summarize results"
            )

            return plan

        # -------------------------
        # General Chat
        # -------------------------

        plan["intent"] = "chat"

        self.add_step(
            plan,
            "Answer user"
        )

        return plan

    def add_step(self, plan, description):

        plan["steps"].append(description)

        plan["remaining"].append(description)

    def complete_step(self, plan, description):

        if description in plan["remaining"]:

            plan["remaining"].remove(description)

        if description not in plan["completed"]:

            plan["completed"].append(description)

    def summary(self, plan):

        return (
            f"Goal: {plan['goal']}\n"
            f"Intent: {plan['intent']}\n"
            f"Completed: {len(plan['completed'])}\n"
            f"Remaining: {len(plan['remaining'])}"
        )