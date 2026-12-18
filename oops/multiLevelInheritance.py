class dog():
    type="animal"

class cat(dog):
    legs="four"

class goat(cat):
    sound="mehhh"
    def details(self):
        print(f"I am an {self.type}, I have {self.legs} legs and I go '{self.sound}'.")

a=goat()
a.details() 