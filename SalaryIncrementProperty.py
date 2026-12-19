class Employee:
    def __init__(self, salary):
        if salary > 0:
            self._salary = salary
        else:
            raise ValueError("Invalid salary input.")

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value > 0:
            self._salary = value
        else:
            raise ValueError("Invalid  input.")

    def increment(self, increment):
        if increment > 0:
            print(f"Salary gets increment of: {increment}")
            self._salary += increment
        else:
            print("Invalid increment input.")


try:
    a = Employee(-50000)
    a.increment(5000)
    print(a.salary)
except ValueError as error:
    print(error)
