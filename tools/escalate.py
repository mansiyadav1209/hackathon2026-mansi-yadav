def escalate(ticket_id, reason, priority):

    return {
        "ticket_id": ticket_id,
        "status": "escalated",
        "priority": priority,
        "reason": reason
    }