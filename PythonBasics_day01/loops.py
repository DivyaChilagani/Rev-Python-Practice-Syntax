# n = 5
# while n > 0:
#     n -= 1
#     if n == 2:
#         break
#     print(n)

# print("loop ended")

# tup = ("apple", "banana", "cherry")
# for x in tup:
#     print(x)

states = {
    'Florida' : 'EST and CST',
    'Hawaii' : 'HST',
    'Arizona' : 'DST',
    'Colorado' : 'MST',
    'Idaho' : 'MST and PST',
    'Texas' : 'CST and MST',
    'Washington' : 'PST',
    'Wisconsin' : 'CST'
}

for x in states.keys():
    print(x)

for y in states.values() :
    print(y)