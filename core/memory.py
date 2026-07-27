import json
from pathlib import Path
from core.paths import MEMORY_DIR

class Memory:

    def __init__(self):

        self.folder = MEMORY_DIR
        self.folder.mkdir(parents=True, exist_ok=True)

        self.facts_file = self.folder / "facts.json"
        self.history_file = self.folder / "history.json"
        self.todo_file = self.folder / "todo.json"

        self._create_if_missing(self.facts_file, {})
        self._create_if_missing(self.history_file, [])
        self._create_if_missing(self.todo_file, [])

    def _create_if_missing(self, file, default):

        if not file.exists():

            file.write_text(
                json.dumps(default, indent=4),
                encoding="utf-8"
            )

    # ------------------------
    # FACTS
    # ------------------------

    def remember(self, key, value):

        facts = self.load_facts()

        facts[key] = value

        self.save_facts(facts)

    def forget(self, key):

        facts = self.load_facts()

        if key in facts:
            del facts[key]

        self.save_facts(facts)

    def load_facts(self):

        return json.loads(
            self.facts_file.read_text(
                encoding="utf-8"
            )
        )

    def save_facts(self, facts):

        self.facts_file.write_text(
            json.dumps(
                facts,
                indent=4
            ),
            encoding="utf-8"
        )

    # ------------------------
    # HISTORY
    # ------------------------

    def add_history(self, role, content):

        history = self.load_history()

        history.append(
            {
                "role": role,
                "content": content
            }
        )

        history = history[-100:]

        self.save_history(history)

    def load_history(self):

        return json.loads(
            self.history_file.read_text(
                encoding="utf-8"
            )
        )

    def save_history(self, history):

        self.history_file.write_text(
            json.dumps(
                history,
                indent=4
            ),
            encoding="utf-8"
        )

    # ------------------------
    # TODO
    # ------------------------

    def add_todo(self, task):

        todos = self.load_todos()

        todos.append(
            {
                "task": task,
                "done": False
            }
        )

        self.save_todos(todos)

    def complete_todo(self, index):

        todos = self.load_todos()

        if 0 <= index < len(todos):
            todos[index]["done"] = True

        self.save_todos(todos)

    def load_todos(self):

        return json.loads(
            self.todo_file.read_text(
                encoding="utf-8"
            )
        )

    def save_todos(self, todos):

        self.todo_file.write_text(
            json.dumps(
                todos,
                indent=4
            ),
            encoding="utf-8"
        )

    # ------------------------
    # SEARCH
    # ------------------------

    def search(self, keyword):

        keyword = keyword.lower()

        matches = []

        for item in self.load_history():

            if keyword in item["content"].lower():

                matches.append(item)

        return matches