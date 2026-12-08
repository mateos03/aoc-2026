arr = [1, 2, 2, 1, 3, 1, 6]

one = arr.index(1)

two = arr.index(1, one+1)

print("one " + str(one), "two " + str(two))