class Dog:
    # Class variable
    species = "Canine"

    def __init__(self, name, age):
        # Instance variables
        self.name = name
        self.age = age

# Create objects
dog1 = Dog("Buddy", 3)
dog2 = Dog("Charlie", 5)

# Access class and instance variables
print(dog1.species)
print(dog1.name)
print(dog2.name)

# Modify instance variables
dog1.name = "Max"
print(dog1.name) #(updated instance variable)

# Modify class variable
dog1.species = "Feline"
print(dog1.species)
print(dog2.species)