try:
    int("abc")
except ValueError as e:
    print(f"ValueError: {e}")

#-------------------------------------------#

try:
    "hello"+5
except TypeError as e:
    print(f"TypeError: {e}")

#--------------------------------------------#

try:
    d = {'a':1}
    value = d['b']
except KeyError as e:
    print(f"KeyError: {e}")

#---------------------------------------------#

try: 
    list = [1, 2, 3]
    val = list[5]
except IndexError as e:
    print(f"IndexError: {e}")

# AttributeError - Attribute doesn't exists 

try:
    num = 42
    num.append(1)
except AttributeError as e:
    print(f"ArrtibuteError: {e}")