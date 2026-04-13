from riders import create_rider
from drivers import create_driver
from matching import find_nearest_driver, distance, estimate_eta
from surge_pricing import calculate_surge, calculate_price


# Create drivers
drivers = [
    create_driver("D1", 5, 2),
    create_driver("D2", 1, 1),
    create_driver("D3", 4, 4)
]


# Create riders
riders = [
    create_rider("R1", 2, 3),
    create_rider("R2", 3, 3),
    create_rider("R3", 6, 2),
    create_rider("R4", 7, 1)
]

# Match riders with drivers
for rider in riders:

    driver = find_nearest_driver(rider, drivers)

    if driver:

        dist = distance(rider.location, driver.location)
        surge = calculate_surge(dist)
        eta = estimate_eta(dist)
        price = calculate_price(50, dist, surge)

        print("Rider:", rider.rider_id)
        print("Driver:", driver.driver_id)
        print("Driver Rating:", driver.rating)
        print("Distance:", round(dist,2))
        print("ETA:", eta, "minutes")
        print("Price:", round(price,2))
        print("Surge Multiplier:", surge)
        print("-------------------------")

    else:
        print("No drivers available for rider", rider.rider_id)