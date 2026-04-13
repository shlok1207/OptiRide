class Rider:

    def __init__(self, rider_id, x, y):
        self.rider_id = rider_id
        self.location = (x, y)


def create_rider(rider_id, x, y):

    rider = Rider(rider_id, x, y)

    return rider
if __name__ == "__main__":

    r1 = create_rider("R1", 2, 3)

    print("Rider Created")
    print("ID:", r1.rider_id)
    print("Location:", r1.location)