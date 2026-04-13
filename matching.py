import heapq
import math


def distance(loc1, loc2):
    
    return math.sqrt((loc1[0] - loc2[0])**2 + (loc1[1] - loc2[1])**2)

def estimate_eta(distance):

    driver_speed = 30  # km per hour

    eta = (distance / driver_speed) * 60

    return round(eta, 2)


def find_nearest_driver(rider, drivers):

    heap = []

    for driver in drivers:

        if driver.available:

            dist = distance(rider.location, driver.location)

            priority = dist / driver.rating
            heapq.heappush(heap, (priority, driver.driver_id, driver))

    if heap:
        nearest_driver = heapq.heappop(heap)[2]
        nearest_driver.available = False
        return nearest_driver

    return None



from riders import create_rider
from drivers import create_driver

if __name__ == "__main__":

    drivers = [
        create_driver("D1", 5, 2),
        create_driver("D2", 1, 1),
        create_driver("D3", 4, 4)
    ]

    rider = create_rider("R1", 2, 3)

    driver = find_nearest_driver(rider, drivers)

    if driver:
        print("Rider:", rider.rider_id)
        print("Assigned Driver:", driver.driver_id)
    else:
        print("No drivers available")