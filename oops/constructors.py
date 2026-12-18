class phone():

    # default constructor
    # def __init__(self):
    #     self.company="infinix"

    # parameterized constructor
    def __init__(self,company,model, price):
        self.company=company
        self.model=model
        self.price=price

    def show_details(self):
        print(f"company:{self.company}\nmodel:{self.model}\nprice:{self.price}")

phone1=phone("infinix","gt20 pro",25000)
phone1.show_details()

print()

phone2=phone("samsung","s20 ultra",45000)
phone2.show_details()