class vehicle:
    def wheels(self):
        print("unknown")

class car(vehicle):
    def wheels(self):
        print(f"{type(self).__name__} has 4 wheels")


class bike(vehicle):
    def wheels(self):
        print(f"{type(self).__name__} has 2 wheels")

gaadi = [car(), bike(), vehicle()]

for a in gaadi:
    a.wheels()