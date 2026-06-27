#Replace last value of tuples in a list with 100
lst = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]
updated = [t[:-1] + (100,) for t in lst]
print("Updated list:", updated)
