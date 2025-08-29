a = [1, 2, 3, 4]
y = map(lambda a: a * 2, a)
print(list(y))

from functools import reduce

a = [1, 2, 3, 4]
b = reduce(lambda x, y: x * y, a)

print(b)