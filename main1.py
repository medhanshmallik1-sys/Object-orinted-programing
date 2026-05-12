class vehicle:
    def __init__(self, max_speed, milage):
        self.max_speed = max_speed
        self.milage = milage
a = int(input("Enter the max speed of the vehicle: "))        
b = int(input("Enter the milage of the vehicle: "))
modlX = vehicle(a, b)
print("The max speed of the vehicle:", modlX.max_speed)
print("The milage of the vehicle:", modlX.milage)