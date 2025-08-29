class Protected:
    def __init__(self):
        self._age = 22

class Subclass(Protected):
    def display(self):
        print(self._age)

obj = Subclass()
obj.display()
