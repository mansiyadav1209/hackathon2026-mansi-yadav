# import json
# import os


# class TicketQueue:

#     def __init__(self):
#         self.file = "data/queue.json"

#     def add(self, ticket):

#         os.makedirs("data", exist_ok=True)

#         try:
#             with open(self.file, "r") as f:
#                 data = json.load(f)
#         except:
#             data = []

#         data.append(ticket)

#         with open(self.file, "w") as f:
#             json.dump(data, f, indent=2)

#     def get_all(self):

#         try:
#             with open(self.file, "r") as f:
#                 return json.load(f)
#         except:
#             return []

#     def clear(self):

#         with open(self.file, "w") as f:
#             json.dump([], f)


# queue = TicketQueue()
import json
import os


class TicketQueue:

    def __init__(self):
        self.file = "data/queue.json"

    def add(self, ticket):

        os.makedirs("data", exist_ok=True)

        ticket["status"] = "queued"

        try:
            with open(self.file, "r") as f:
                data = json.load(f)
        except:
            data = []

        data.append(ticket)

        with open(self.file, "w") as f:
            json.dump(data, f, indent=2)

    def get_all(self):

        try:
            with open(self.file, "r") as f:
                return json.load(f)
        except:
            return []

    def update_status(self, ticket_id, status):

        tickets = self.get_all()

        for t in tickets:
            if t["ticket_id"] == ticket_id:
                t["status"] = status

        with open(self.file, "w") as f:
            json.dump(tickets, f, indent=2)


queue = TicketQueue()