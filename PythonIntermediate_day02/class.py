class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def myfunc(self):
        print("Hello my name is", self.name)
p1 = Person("Divya", 22)
p1.myfunc()
print(p1.name)
print(p1.age)