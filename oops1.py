class employee:
    language = "english"
    salary = 12312321

    def getInfo(self):
        print(f"salary is {self.salary} and language is {self.language}")

    @staticmethod
    def printSomething():
        print("something")


chandu=employee()
chandu.getInfo()
chandu.printSomething()