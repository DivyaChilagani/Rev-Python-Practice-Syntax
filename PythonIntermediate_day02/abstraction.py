# Data abstraction in python is a programming concept that hides complex implementation
# details while exposing only essential information and functionalities to users

from abc import ABC, abstractmethod

# Abstract class
class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass # Abstract method (must be implemented in child classes)

# concrete class (inherits and implements abstract methods)
class Dog(Animal):
    def make_sound(self):
        return "Bark!"
    
class Cat(Animal):
    def make_sound(self):
        return "Meow!"
    
# trying to instantiate an abstract class will cause an error
#a = Animal() # TypeError: Can't instantiate abstract class


dog = Dog()
print(dog.make_sound())

cat = Cat()
print(cat.make_sound())
