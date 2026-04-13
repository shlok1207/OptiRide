def calculate_surge(distance):

    if distance < 2:
        return 1
    elif distance < 5:
        return 1.3
    elif distance < 8:
        return 1.6
    else:
        return 2


def calculate_price(base_fare, distance, surge):

    rate_per_km = 10

    distance_cost = distance * rate_per_km

    price = base_fare + distance_cost

    return price * surge