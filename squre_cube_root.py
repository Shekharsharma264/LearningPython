class calculator:
    def __init__(self,n):
        self.n=n

    @staticmethod
    def greet():
        print("Ehlloo")

    def squre(self):
        print("squre:",self.n*self.n)
    def cube(self):
        print("cube:",self.n*self.n*self.n)
    def root(self):
        print("root:",self.n**0.5)

ehe=calculator(2)
ehe.greet()
ehe.squre()
ehe.cube()
ehe.root() 