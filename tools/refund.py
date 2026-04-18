def check_refund_eligibility(order_id):

    eligible_orders = ["O1001"]

    if order_id in eligible_orders:
        return {
            "eligible": True
        }

    return {
        "eligible": False
    }


def issue_refund(order_id, amount):

    return {
        "order_id": order_id,
        "refund": "issued",
        "amount": amount
    }