# import asyncio
# from agent.planner import Planner
# from agent.executor import Executor
# from agent.memory import AgentMemory
# from audit_logger import logger


# class SupportAgent:

#     def __init__(self):
#         self.planner = Planner()
#         self.executor = Executor()

#     async def handle_ticket(self, ticket):

#         memory = AgentMemory()

#         # Ticket received log
#         logger.log(
#             ticket["ticket_id"],
#             "ticket_received",
#             "started",
#             data=ticket
#         )

#         # Planning
#         plan_data = self.planner.plan(ticket)
#         plan = plan_data["steps"]

#         logger.log(
#             ticket["ticket_id"],
#             "planning",
#             "success",
#             data={"plan": plan}
#         )

#         # Triage log (NEW)
#         logger.log(
#             ticket["ticket_id"],
#             "triage",
#             "success",
#             data={
#                 "priority": plan_data["priority"],
#                 "confidence": plan_data["confidence"]
#             }
#         )

#         # Execute
#         await self.executor.execute(plan, ticket, memory)

#         # Completion log
#         logger.log(
#             ticket["ticket_id"],
#             "completed",
#             "success"
#         )

#         return memory.get_logs()

import asyncio
from agent.planner import Planner
from agent.executor import Executor
from agent.memory import AgentMemory
from audit_logger import logger
from tools.tool_registry import TOOLS


class SupportAgent:

    def __init__(self):
        self.planner = Planner()
        self.executor = Executor()

    async def handle_ticket(self, ticket):

        memory = AgentMemory()

        # Ticket received log
        logger.log(
            ticket["ticket_id"],
            "ticket_received",
            "started",
            data=ticket
        )

        # Planning
        plan_data = self.planner.plan(ticket)
        plan = plan_data["steps"]
        priority = plan_data["priority"]
        confidence = plan_data["confidence"]

        logger.log(
            ticket["ticket_id"],
            "planning",
            "success",
            data={"plan": plan}
        )

        # Triage log
        logger.log(
            ticket["ticket_id"],
            "triage",
            "success",
            data={
                "priority": priority,
                "confidence": confidence
            }
        )

        # 🔴 Confidence-based escalation (NEW)
        if confidence < 0.5:

            logger.log(
                ticket["ticket_id"],
                "low_confidence",
                "failed",
                data={"confidence": confidence}
            )

            TOOLS["escalate"](
                ticket["ticket_id"],
                "Low confidence classification",
                priority
            )

            logger.log(
                ticket["ticket_id"],
                "completed",
                "escalated"
            )

            return memory.get_logs()

        # Execute
        await self.executor.execute(plan, ticket, memory)

        # Completion log
        logger.log(
            ticket["ticket_id"],
            "completed",
            "success"
        )

        return memory.get_logs()