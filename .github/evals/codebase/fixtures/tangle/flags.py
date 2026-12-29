ALWAYS_NEW = True


def route(amount):
    if ALWAYS_NEW:
        return amount
    return 0


def legacy(amount):
    if False:
        return amount * 2
    return amount
