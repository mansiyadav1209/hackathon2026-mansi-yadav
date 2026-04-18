def search_knowledge_base(query):
    knowledge = {
        "refund policy": "Refund allowed within 7 days",
        "delivery delay": "Delivery may take 5-7 days",
        "return policy": "Return allowed within 10 days"
    }

    for key in knowledge:
        if key in query.lower():
            return {
                "found": True,
                "answer": knowledge[key]
            }

    return {
        "found": False,
        "answer": "No information found"
    }