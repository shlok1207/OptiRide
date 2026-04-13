import random


class Driver:
    def __init__(self, driver_id, x, y):
        self.driver_id = driver_id
        self.location = (x, y)
        self.available = True
        self.rating = round(random.uniform(3.5, 5.0), 1)


def create_driver(driver_id, x, y):
    """
    Function to create a new driver
    """
    driver = Driver(driver_id, x, y)
    return driver


def set_driver_unavailable(driver):
    """
    Mark driver as unavailable after ride assignment
    """
    driver.available = False


def print_driver(driver):
    """
    Print driver details (useful for testing)
    """
    print("Driver ID:", driver.driver_id)
    print("Location:", driver.location)
    print("Available:", driver.available)
    print("----------------------")


if __name__ == "__main__":

    d1 = create_driver("D1", 5, 2)
    d2 = create_driver("D2", 1, 1)
    d3 = create_driver("D3", 4, 4)

    print("Drivers Created\n")

    print_driver(d1)
    print_driver(d2)
    print_driver(d3)