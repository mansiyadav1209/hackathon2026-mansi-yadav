# import json
# import asyncio
# from agent.agent import SupportAgent
# from audit_logger import logger


# async def main():

#     print("Starting Agent...")

#     agent = SupportAgent()

#     with open("data/tickets.json") as f:
#         tickets = json.load(f)

#     print(f"Loaded {len(tickets)} tickets")

#     tasks = [agent.handle_ticket(ticket) for ticket in tickets]

#     await asyncio.gather(*tasks)

#     logger.save()

#     print("Processing Complete!")
#     print("Check logs/audit_log.json")


# if __name__ == "__main__":
#     asyncio.run(main())

import asyncio
import json
from agent.agent import SupportAgent


async def main():

    print("Starting Agent...")

    # Load tickets
    with open("data/tickets.json", "r") as f:
        tickets = json.load(f)

    print(f"Loaded {len(tickets)} tickets")

    agent = SupportAgent()

    # Parallel execution
    tasks = [
        agent.handle_ticket(ticket)
        for ticket in tickets
    ]

    await asyncio.gather(*tasks)

    print("Processing Complete!")
    print("Check logs/audit_log.json")


if __name__ == "__main__":
    asyncio.run(main())