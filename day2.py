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
            lastCharIndex = charIndex
            continue

        if charIndex < lastCharIndex:
            result += len(order) - (lastCharIndex - charIndex)
            lastCharIndex = charIndex
            continue

    return result

print(distance_travelled(data))

def rearrange_data(data):
    charSeen = [True, False, False, False, False, False]
    arr = ["r"]

    for char in data: 
        charIndex = order.index(char)

        if not charSeen[charIndex]:
            
            for i in range(len(charSeen) - 1):
                nextCharIndex = charIndex - i
                if charSeen[nextCharIndex] and nextCharIndex != 0 and charIndex > order.index(order[nextCharIndex]):
                    arr.insert(arr.index(order[nextCharIndex]), char)
                    charSeen[charIndex] = True
                    break
                
            if not charSeen[charIndex]:
                arr.append(char)
                charSeen[charIndex] = True
                
        else:
            arr.insert(arr.index(char), char)
                                
    arr.remove("r")
    
    return arr

print(distance_travelled(rearrange_data(data)))