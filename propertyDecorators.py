class student:
    def __init__(self,name,marks):
        self._name=name
        self._marks=marks

    @property
    def marks(self):
        return self._marks

    @marks.setter
    def marks(self,value):
        if( value>=0 and value<=100 ):
            self._marks=value
        else:
            print("Invalid input")

    @property
    def grade(self):
        if self._marks>=40:
            return "pass"
        return "fail"

s=student("chandu",12)
print(s.marks)
print(s.grade)

print()
s.marks=77
print(s.grade)
print(s.marks)

print()
s.marks=150
print(s.marks)