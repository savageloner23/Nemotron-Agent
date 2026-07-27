from collections import deque


class Workflow:

    def __init__(self):

        self.goal = ""

        self.queue = deque()

        self.completed = []

        self.failed = []

        self.visited_files = set()

        self.executed_commands = set()

    # -------------------------
    # Start a workflow
    # -------------------------

    def start(self, goal):

        self.goal = goal

        self.queue.clear()

        self.completed.clear()

        self.failed.clear()

        self.visited_files.clear()

        self.executed_commands.clear()

    # -------------------------
    # Queue management
    # -------------------------

    def add(self, action):

        self.queue.append(action)

    def next(self):

        if self.queue:

            return self.queue.popleft()

        return None

    def has_work(self):

        return len(self.queue) > 0

    # -------------------------
    # Completion
    # -------------------------

    def complete(self, action):

        self.completed.append(action)

    def fail(self, action):

        self.failed.append(action)

    # -------------------------
    # Cache
    # -------------------------

    def file_seen(self, filename):

        return filename in self.visited_files

    def remember_file(self, filename):

        self.visited_files.add(filename)

    def command_seen(self, command):

        return command in self.executed_commands

    def remember_command(self, command):

        self.executed_commands.add(command)

    # -------------------------
    # Summary
    # -------------------------

    def summary(self):

        return {

            "goal": self.goal,

            "queued": len(self.queue),

            "completed": len(self.completed),

            "failed": len(self.failed),

            "cached_files": len(self.visited_files),

            "cached_commands": len(self.executed_commands)

        }