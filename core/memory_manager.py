import json
from pathlib import Path


class MemoryManager:

    def __init__(self):

        self.file = Path("memory/facts.json")

        self.file.parent.mkdir(
            exist_ok=True
        )

        if not self.file.exists():

            self.file.write_text("{}")

    def load(self):

        return json.loads(
            self.file.read_text()
        )

    def save(self, data):

        self.file.write_text(
            json.dumps(
                data,
                indent=4
            )
        )

    def remember(self, key, value):

        data = self.load()

        data[key] = value

        self.save(data)

    def recall(self, key):

        return self.load().get(key)

    def all(self):

        return self.load()