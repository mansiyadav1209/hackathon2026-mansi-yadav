# import asyncio
# from agent.agent import SupportAgent
# from queue_manager import queue


# async def worker():

#     agent = SupportAgent()

#     while True:

#         tickets = queue.get_all()

#         if tickets:

#             print(f"Processing {len(tickets)} tickets")

#             tasks = [
#                 agent.handle_ticket(ticket)
#                 for ticket in tickets
#             ]

#             await asyncio.gather(*tasks)

#             queue.clear()

#         await asyncio.sleep(5)


# if __name__ == "__main__":
#     asyncio.run(worker())
import asyncio
from agent.agent import SupportAgent
from queue_manager import queue


async def worker():

    agent = SupportAgent()

    while True:

        tickets = queue.get_all()

        for ticket in tickets:

            if ticket["status"] == "queued":

                queue.update_status(ticket["ticket_id"], "processing")

                try:
                    await agent.handle_ticket(ticket)

                    queue.update_status(
                        ticket["ticket_id"],
                        "completed"
                    )

                except Exception:

                    queue.update_status(
                        ticket["ticket_id"],
                        "failed"
                    )

        await asyncio.sleep(2)


if __name__ == "__main__":
    asyncio.run(worker())