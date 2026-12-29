rates = {
    "standard": 100,
    "priority": 150,
    "express": 200
}

def calculate_fee(kind, quantity):
    if kind not in rates:
        raise ValueError("Invalid delivery type")

    if quantity <= 0:
        raise ValueError("Invalid quantity")

    return rates[kind] * quantity