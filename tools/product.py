def get_product(product_id):

    products = {
        "P100": {
            "name": "Wireless Mouse",
            "price": 499,
            "category": "electronics"
        },
        "P200": {
            "name": "Keyboard",
            "price": 999,
            "category": "electronics"
        }
    }

    return products.get(product_id, {"error": "Product not found"})