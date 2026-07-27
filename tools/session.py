import json

from pathlib import Path


class SessionTool:

    def __init__(self):

        self.file = Path("memory/session.json")

        self.file.parent.mkdir(
            exist_ok=True
        )

        if not self.file.exists():

            self.file.write_text(
                "{}",
                encoding="utf-8"
            )

    def load(self):

        return json.loads(

            self.file.read_text(
                encoding="utf-8"
            )

        )

    def save(self, data):

        self.file.write_text(

            json.dumps(
                data,
                indent=4
            ),

            encoding="utf-8"

        )

        return "Session updated."

    def remember(self, key, value):

        data = self.load()

        data[key] = value

        self.save(data)

        return f"Remembered {key}"

    def recall(self, key):

        return self.load().get(
            key,
            "Unknown"
        )

    def clear(self):

        self.save({})

        return "Session cleared."