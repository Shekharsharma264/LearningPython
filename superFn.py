class employee:
    def __init__(self,name):
        self.name=name

class programmer(employee):
    def __init__(self, name,language):
        super().__init__(name)
        self.language=language

p=programmer("chandu","python")
print(p.name,p.language)