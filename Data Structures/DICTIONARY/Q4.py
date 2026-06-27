#Iterate over dictionary
d = {1: "A", 2: "B", 3: "C"}

print("Keys:")
for k in d.keys():
    print(k)

print("Values:")
for v in d.values():
    print(v)

print("Keys & Values:")
for k, v in d.items():
    print(k, ":", v)
