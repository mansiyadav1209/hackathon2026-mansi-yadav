import random
import time


def get_order(order_id):
    if random.random() < 0.1:
        raise TimeoutError("Order service timeout")

    return {
        "order_id": order_id,
        "status": random.choice(["delivered", "shipped", "processing"]),
        "amount": random.randint(50, 500)
    }


def check_refund_eligibility(order_id):
    if random.random() < 0.2:
        raise ValueError("Malformed eligibility response")
    

    return {
        "eligible": random.choice([True, False]),
        "reason": "Within return window"
    }

def get_customer(email):
    return {
        "email": email,
        "tier": random.choice(["gold", "silver", "basic"])
    }


def issue_refund(order_id, amount):
    return {
        "refund": "success",
        "amount": amount
    }


def send_reply(ticket_id, message):
    return {
        "ticket_id": ticket_id,
        "status": "sent"
    }


def escalate(ticket_id, summary, priority):
    return {
        "ticket_id": ticket_id,
        "status": "escalated",
        "priority": priority
    }


def search_knowledge_base(query):
    return {
        "result": "Policy found",
        "confidence": 0.8
    }

    