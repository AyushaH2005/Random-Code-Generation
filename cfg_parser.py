grammar = {
    "S": [["a", "S", "b"], []]
}

def generate(n):
    if n == 0:
        return ""
    return "a" + generate(n-1) + "b"

for i in range(4):
    print(generate(i))