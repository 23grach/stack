from billing import bill


def ship_order(amount):
    billed = bill(amount)
    return billed
