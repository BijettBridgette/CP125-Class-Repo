def get_rate_per_kg(destination):

    if destination == "Domestic":
        rate = 5.0
    else:
        rate = 15.0
    return rate


def get_express_charge(is_express):

    if is_express:
        return 10.0
    else:
        return 0.0


def calculate_shipping_quote(weight, destination, is_express):

    rate = get_rate_per_kg(destination)
    express_charge = get_express_charge(is_express)
    return (weight * rate) + express_charge
