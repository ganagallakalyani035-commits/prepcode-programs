class vehicle:
    def start(self):
        print("vehicle is starting")
class car(vehicle):
    def move(self):
        print("car is moving")
class bike(car):
    def rev(self):
        print("bike is starting")
d=bike()
d.start()
d.move()
d.rev()