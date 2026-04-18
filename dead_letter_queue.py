import json
import os


class DeadLetterQueue:

    def __init__(self):
        self.filepath = "logs/dead_letter_queue.json"

    def add(self, ticket, reason):

        os.makedirs("logs", exist_ok=True)

        entry = {
            "ticket": ticket,
            "reason": reason
        }

        try:
            with open(self.filepath, "r") as f:
                data = json.load(f)
        except:
            data = []

        data.append(entry)

        with open(self.filepath, "w") as f:
            json.dump(data, f, indent=2)


dlq = DeadLetterQueue()