class father:
    eyeColor="brown"
    def eye(self):
        print(f"i have {self.eyeColor} eyes.")

class mother:
    hairType="curly"
    def hair(self):
        print(f"i have {self.hairType} hairs.")

class child(father,mother):
    def details(self):
        print(f"i have {self.eyeColor} and {self.hairType} hairs.")

a=child()
a.details()