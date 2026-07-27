import json
from pathlib import Path


class MemoryTool:

    FILE = Path("memory/todo.json")

    def load(self):

        if not self.FILE.exists():
            return {"items": []}

        return json.loads(self.FILE.read_text())

    def save(self, data):

        self.FILE.write_text(
            json.dumps(data, indent=4)
        )

    def add(self, text):

        data = self.load()

        data["items"].append(
            {
                "task": text,
                "done": False
            }
        )

        self.save(data)

        return "Task added."

    def complete(self, index):

        data = self.load()

        if index < len(data["items"]):
            data["items"][index]["done"] = True

        self.save(data)

        return "Done."

    def show(self):

        return self.load()