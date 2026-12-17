class vehicle:
    def show(self):
        print("show method")
class bike(vehicle):
    def call(self):
        print("bike")
s=bike()
s.show()
s.call()        