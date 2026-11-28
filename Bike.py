class Bike:

    def __init__(self, speed=0):
        self.speed = speed
        self.odometer = 0
        self.time = 0
    def bike_name(self):
        return "Bike"

    def accelerate(self):
        self.speed += 10

    def brake(self):
        self.speed -= 10

    def step(self):
        self.odometer += self.speed
        self.time += 1

    def average_speed(self):
        if self.time == 0:
            return 0
        return self.odometer / self.time


if __name__ == '__main__':

    my_bike = Bike()

    print("I'm a bike!")

    while True:

        action = input(
            "What should I do? [A]ccelerate, [B]rake, "
            "[O]dometer, [S]peed, or [Q]uit? "
        ).upper()

        if action == 'Q':
            print("Exiting bike simulation...")
            break

        if action not in "ABOS" or len(action) != 1:
            print("Invalid action!")
            continue

        if action == 'A':
            my_bike.accelerate()
            print("Accelerating...")

        elif action == 'B':
            my_bike.brake()
            print("Braking...")

        elif action == 'O':
            print("Distance:", my_bike.odometer, "km")

        elif action == 'S':
            print("Average speed:", my_bike.average_speed(), "kph")

        my_bike.step()