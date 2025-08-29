import json

# json to dict use loads()
x = '{"name" : "xyx", "age":32}'
z = json.loads(x)
print(z["name"])
print(z["age"])

# dict to json use dumps()
s = {
    "name" : "sahi",
    "age" : 34
}

y = json.dumps(s)

print(y)