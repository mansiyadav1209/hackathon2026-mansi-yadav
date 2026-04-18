# import asyncio
# from audit_logger import logger
# from tools.tool_registry import TOOLS
# from dead_letter_queue import dlq


# class Executor:

#     async def execute(self, plan, ticket, memory):
#         context = {}

#         for step in plan:

#             retries = 3
#             delay = 1

#             for attempt in range(retries):

#                 try:
#                     logger.log(
#                         ticket["ticket_id"],
#                         step,
#                         "started",
#                         data={"attempt": attempt + 1}
#                     )

#                     tool = TOOLS[step]

#                     if step == "get_customer":
#                         result = tool(ticket["email"])

#                     elif step == "get_order":
#                         result = tool(ticket["order_id"])

#                     elif step == "check_refund_eligibility":
#                         result = tool(ticket["order_id"])

#                     elif step == "issue_refund":
#                         result = tool(ticket["order_id"], 100)

#                     elif step == "send_reply":
#                         result = tool(ticket["ticket_id"], "Refund processed")

#                     memory.add({"step": step, "result": result})

#                     logger.log(
#                         ticket["ticket_id"],
#                         step,
#                         "success",
#                         data=result
#                     )

#                     break

#                 except Exception as e:

#                     logger.log(
#                         ticket["ticket_id"],
#                         step,
#                         "retry",
#                         error=str(e),
#                         data={"attempt": attempt + 1}
#                     )

#                     await asyncio.sleep(delay)
#                     delay *= 2

#                     if attempt == retries - 1:

#                         memory.add({"step": step, "error": str(e)})

#                         logger.log(
#                             ticket["ticket_id"],
#                             step,
#                             "failed",
#                             error=str(e)
#                         )

#                         escalate_result = TOOLS["escalate"](
#                             ticket["ticket_id"],
#                             "Tool failure after retries",
#                             "high"
#                         )

#                         logger.log(
#                             ticket["ticket_id"],
#                             "escalate",
#                             "success",
#                             data=escalate_result
#                         )

#                         dlq.add(ticket, str(e))
#                         return

import asyncio
from audit_logger import logger
from tools.tool_registry import TOOLS
from dead_letter_queue import dlq


class Executor:

    async def execute(self, plan, ticket, memory):

        context = {}

        for step in plan:

            retries = 3
            delay = 1

            for attempt in range(retries):

                try:

                    logger.log(
                        ticket["ticket_id"],
                        step,
                        "started",
                        data={"attempt": attempt + 1}
                    )

                    tool = TOOLS[step]

                    # Tool Routing
                    if step == "get_customer":
                        result = tool(ticket["email"])
                        context["customer"] = result

                    elif step == "get_order":
                        result = tool(ticket["order_id"])
                        context["order"] = result

                    elif step == "get_product":
                        result = tool(ticket.get("product_id", "P100"))
                        context["product"] = result

                    elif step == "search_knowledge_base":
                        result = tool(ticket["message"])
                        context["knowledge"] = result

                    elif step == "check_refund_eligibility":
                        result = tool(ticket["order_id"])
                        context["eligibility"] = result

                    elif step == "issue_refund":
                        amount = context.get("order", {}).get("amount", 100)
                        result = tool(ticket["order_id"], amount)
                        context["refund"] = result

                    elif step == "send_reply":

                        # Smart reply generation
                        reply = "Your request has been processed."

                        if "refund" in context:
                            reply = "Refund processed successfully"

                        elif "order" in context:
                            reply = f"Order status: {context['order'].get('status')}"

                        elif "product" in context:
                            reply = f"Product info: {context['product']}"

                        elif "knowledge" in context:
                            reply = context["knowledge"].get(
                                "answer",
                                "Here is the information"
                            )

                        result = tool(ticket["ticket_id"], reply)

                    elif step == "escalate":
                        result = tool(
                            ticket["ticket_id"],
                            "Manual review required",
                            "high"
                        )

                    else:
                        result = tool()

                    memory.add({"step": step, "result": result})

                    logger.log(
                        ticket["ticket_id"],
                        step,
                        "success",
                        data=result
                    )

                    break

                except Exception as e:

                    logger.log(
                        ticket["ticket_id"],
                        step,
                        "retry",
                        error=str(e),
                        data={"attempt": attempt + 1}
                    )

                    await asyncio.sleep(delay)
                    delay *= 2

                    # Final Failure
                    if attempt == retries - 1:

                        memory.add({"step": step, "error": str(e)})

                        logger.log(
                            ticket["ticket_id"],
                            step,
                            "failed",
                            error=str(e)
                        )

                        escalate_result = TOOLS["escalate"](
                            ticket["ticket_id"],
                            "Tool failure after retries",
                            "high"
                        )

                        logger.log(
                            ticket["ticket_id"],
                            "escalate",
                            "success",
                            data=escalate_result
                        )

                        dlq.add(ticket, str(e))

                        return