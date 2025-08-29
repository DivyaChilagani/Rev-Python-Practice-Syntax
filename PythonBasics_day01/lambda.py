n = lambda x: "Positive" if x > 0 else "Negative" if x < 0  else "Zero"

print(n(5))
print(n(-2))
print(n(0))


sq = lambda y: y ** 2
print(sq(3))

def sqdef(x):
    return x ** 2

print(sqdef(3))