# def ops(ops, x, y):
#     return ops(x, y)

# def add(a, b):
#     return a + b
# def multiply(a, b):
#     return a * b

# res1 = ops(add, 3, 4)
# res2 = ops(multiply, 5, 10)

# print(res1, res2)

# add = lambda x, y: x + y
# print(add(2, 3))

# nums = [1, 2, 3, 4, 5]
# sqr = list(map(lambda x: x ** 2, nums))
# print(sqr)

# students = [
#     ("John", 25),
#     ("Emily", 30),
#     ("Adam", 22)
# ]

# students.sort(key = lambda x : x[1])
# print(students)

# default values passed to params
# def greet(name = "Guest"):
#     print("Hello,",name)

# greet()
# greet("Divya")

def details():
    name = "Divya"
    age = 22
    return name, age

n, a = details()
print("Name:", n, "|Age:", a)