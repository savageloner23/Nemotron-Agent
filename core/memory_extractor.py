import re


class MemoryExtractor:

    PATTERNS = [

        (r"my name is (.+)", "name"),

        (r"i am (.+)", "identity"),

        (r"i'm (.+)", "identity"),

        (r"i live in (.+)", "location"),

        (r"i am from (.+)", "location"),

        (r"my email is (.+)", "email"),

        (r"my phone number is (.+)", "phone"),

        (r"i use (.+)", "uses"),

        (r"i like (.+)", "likes"),

        (r"i love (.+)", "likes"),

        (r"i prefer (.+)", "preference"),

        (r"my favorite (.+) is (.+)", "favorite"),

        (r"i work at (.+)", "work"),

        (r"i work for (.+)", "work"),

        (r"my project is (.+)", "project"),

        (r"i'm building (.+)", "project"),

        (r"i am building (.+)", "project"),

        (r"my goal is (.+)", "goal"),

        (r"i want to (.+)", "goal"),

        (r"i need to (.+)", "goal"),

    ]

    def extract(self, text):

        text = text.lower()

        memories = {}

        for pattern, key in self.PATTERNS:

            match = re.search(pattern, text)

            if match:

                if len(match.groups()) == 1:

                    memories[key] = match.group(1).strip()

                else:

                    memories[key] = " | ".join(
                        x.strip()
                        for x in match.groups()
                    )

        return memories