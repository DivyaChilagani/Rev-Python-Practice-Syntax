l = [lambda arg = x: arg * 10 for x in range(1, 5)]
for i in l:
    print(i)

check = lambda x : "Even" if x % 2 == 0 else "Odd"

print(check(4))
print(check(5))

calc = lambda x, y: (x + y, x * y) 

res = calc(3, 4)
print(res)