def send_reply(ticket_id, message):

    return {
        "ticket_id": ticket_id,
        "reply": message,
        "status": "sent"
    }