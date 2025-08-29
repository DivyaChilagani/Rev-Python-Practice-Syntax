# def greet(name) :
#     return f"Hello, {name}!"

# msg = greet("Divya")
# print(msg)

# def sum_nums(*args) :
#     total = 0
#     for num in args:
#         total += num
#     return total

# res = sum_nums(1, 2, 3, 4, 5)
# print(res)

def display(**kwargs) :
    for key, value in kwargs.items():
        print(f"{key} : {value}")

display(Name = "Divya", Age = 22, City = "Warangal")