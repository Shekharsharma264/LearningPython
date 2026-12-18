class employee:
    company="microsoft"
    def show(self):
        print(f"heyy,My company is {self.company}")

class programmer(employee):
    company="Amazon"
    def greet(self):
        print("Hey i am a programmer.")

a=employee()
b=programmer()

a.show()
b.show()