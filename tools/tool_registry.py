# from tools.mock_tools import *

# TOOLS = {
#     "get_order": get_order,
#     "check_refund_eligibility": check_refund_eligibility,
#     "get_customer": get_customer,
#     "issue_refund": issue_refund,
#     "send_reply": send_reply,
#     "search_knowledge_base": search_knowledge_base,
#     "escalate": escalate
# }
# from tools.customer import get_customer
# from tools.order import get_order
# from tools.refund import check_refund_eligibility, issue_refund
# from tools.reply import send_reply
# from tools.escalate import escalate
# from tools.knowledge_base import search_knowledge_base
# from tools.product import get_product

# TOOLS = {
#     "get_customer": get_customer,
#     "get_order": get_order,
#     "check_refund_eligibility": check_refund_eligibility,
#     "issue_refund": issue_refund,
#     "send_reply": send_reply,
#     "escalate": escalate,
#     "search_knowledge_base": search_knowledge_base,
#     "get_product": get_product
# }

from tools.customer import get_customer
from tools.order import get_order
from tools.refund import check_refund_eligibility, issue_refund
from tools.reply import send_reply
from tools.escalate import escalate
from tools.knowledge_base import search_knowledge_base
from tools.product import get_product


TOOLS = {
    "get_customer": get_customer,
    "get_order": get_order,
    "check_refund_eligibility": check_refund_eligibility,
    "issue_refund": issue_refund,
    "send_reply": send_reply,
    "escalate": escalate,
    "search_knowledge_base": search_knowledge_base,
    "get_product": get_product
}