class vehicle:
    def start(self):
        print("vehicle is starting")
class car(vehicle):
    def move(self):
        print("car is moving")
class bike(vehicle):
    def rev(self):
        print("bike is starting")
c=car()
c.start()
c.move()
d=bike()
d.rev()
d.start()