class employee:
    id=23

    @classmethod
    def show(cls):
        print(f"Employee id is: {cls.id}")

a=employee()
a.id=45
a.show()