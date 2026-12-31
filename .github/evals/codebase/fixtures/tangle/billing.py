from shipping import ship_order


TAX = 0.2


def bill(amount):
    tax = amount * 0.2
    total = amount + tax
    return total


def bill_and_ship(amount):
    total = bill(amount)
    ship_order(total)
    return total
