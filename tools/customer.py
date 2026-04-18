def get_customer(email):

    customers = {
        "user@test.com": {
            "email": "user@test.com",
            "tier": "gold"
        },
        "basic@test.com": {
            "email": "basic@test.com",
            "tier": "basic"
        }
    }

    if email not in customers:
        raise Exception("Customer not found")

    return customers[email]