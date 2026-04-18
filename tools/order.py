def get_order(order_id):

    orders = {
        "O1001": {
            "order_id": "O1001",
            "status": "processing",
            "amount": 390
        },
        "O1002": {
            "order_id": "O1002",
            "status": "shipped",
            "amount": 1200
        }
    }

    if order_id not in orders:
        raise Exception("Order not found")

    return orders[order_id]