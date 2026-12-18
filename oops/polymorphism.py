class car:
    def wheels(self):
        print(f"{type(self).__name__} has 4 wheels")


class bike:
    def wheels(self):
        print(f"{type(self).__name__} has 4 wheels")


class truck:
    def wheels(self):
        print(f"{type(self).__name__} has 4 wheels")


vehicles = [car(), bike(), truck()]

for a in vehicles:
    a.wheels()
