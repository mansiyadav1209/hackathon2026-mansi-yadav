
# class Planner:

#     def plan(self, ticket):

#         message = ticket["message"].lower()

#         # Refund Flow
#         if "refund" in message or "return" in message:
#             return {
#                 "steps": [
#                     "get_customer",
#                     "get_order",
#                     "check_refund_eligibility",
#                     "issue_refund",
#                     "send_reply"
#                 ],
#                 "priority": "high",
#                 "confidence": 0.9
#             }

#         # Order Status
#         elif "where" in message or "status" in message:
#             return {
#                 "steps": [
#                     "get_customer",
#                     "get_order",
#                     "send_reply"
#                 ],
#                 "priority": "medium",
#                 "confidence": 0.85
#             }

#         # Unknown
#         else:
#             return {
#                 "steps": [
#                     "get_customer",
#                     "escalate"
#                 ],
#                 "priority": "low",
#                 "confidence": 0.5
#             }

class Planner:

    def plan(self, ticket):

        message = ticket["message"].lower()

        # Refund Flow
        if "refund" in message or "return" in message:
            return {
                "steps": [
                    "get_customer",
                    "get_order",
                    "search_knowledge_base",
                    "check_refund_eligibility",
                    "issue_refund",
                    "send_reply"
                ],
                "priority": "high",
                "confidence": 0.9
            }

        # Order Status
        elif "where" in message or "status" in message:
            return {
                "steps": [
                    "get_customer",
                    "get_order",
                    "search_knowledge_base",
                    "send_reply"
                ],
                "priority": "medium",
                "confidence": 0.85
            }

        # Product Related
        elif "product" in message or "item" in message:
            return {
                "steps": [
                    "get_customer",
                    "get_product",
                    "search_knowledge_base",
                    "send_reply"
                ],
                "priority": "medium",
                "confidence": 0.8
            }

        # Delivery / Delay
        elif "delay" in message or "late" in message:
            return {
                "steps": [
                    "get_customer",
                    "get_order",
                    "search_knowledge_base",
                    "send_reply"
                ],
                "priority": "medium",
                "confidence": 0.7
            }

        # Unknown / Low Confidence
        else:
            return {
                "steps": [
                    "get_customer",
                    "search_knowledge_base",
                    "escalate"
                ],
                "priority": "low",
                "confidence": 0.4
            }