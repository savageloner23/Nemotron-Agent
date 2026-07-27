class TaskManager:

    def create(self, goal, steps):

        return {
            "goal": goal,
            "steps": steps,
            "current": 0,
            "completed": []
        }

    def has_next(self, task):

        return task["current"] < len(task["steps"])

    def current_step(self, task):

        if not self.has_next(task):
            return None

        return task["steps"][task["current"]]

    def finish_step(self, task):

        if self.has_next(task):

            step = task["steps"][task["current"]]

            task["completed"].append(step)

            task["current"] += 1

    def progress(self, task):

        return (
            len(task["completed"]),
            len(task["steps"])
        )
    