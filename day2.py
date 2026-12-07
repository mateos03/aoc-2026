from aocd import data

order = ["r", "o", "y", "g", "b", "v"]

def distance_travelled(data):

    lastCharIndex = order.index("r")

    result = 0

    for char in data:
        charIndex = order.index(char)

        if lastCharIndex == charIndex:
            result += len(order)
            continue
        
        if lastCharIndex < charIndex:
            result += charIndex - lastCharIndex
            lastChar = char
            lastCharIndex = charIndex
            continue

        if charIndex < lastCharIndex:
            result += len(order) - (lastCharIndex - charIndex)
            lastCharIndex = charIndex
            continue

    return result

print(distance_travelled(data))

def rearrange_data(data):
    charSeen = [False, False, False, False, False, False]
    arr = []

    for char in data:
        charIndex = order.index(char)

        if not charSeen[charIndex]:
            for i in range(len(charSeen) - 1):
                if charSeen[charIndex - i]:
                    arr.insert(arr.index(order[charIndex - i]), char)
                    break
                

    return arr
    