from aocd import data
import math

data = data.split("\n")

def part1(data):

    result = 0

    for barcode in data:
        instructions = 1

        i = 0

        while True:
            num_substrings = math.floor(len(barcode) / instructions)

            char = "?"

            for j in range(num_substrings):
                try:
                    if barcode[i + (j * instructions)] != "?" and char == "?":
                        char = barcode[i + (j * instructions)]
                    
                    if barcode[i + (j * instructions)] == char or barcode[i + (j * instructions)] == "?":
                        continue
                    else:
                        i = 0
                        instructions += 1
                        break
                except IndexError:
                    break

            if barcode[i] == barcode[i % instructions] or barcode[i] == "?" or barcode[i % instructions] == "?":
                i += 1
            else:
                i = 0
                instructions += 1
            
            if i >= len(barcode):
                break
        
        result += instructions

    return result

print(part1(data))

data = "".join(data)

def part2(barcode):
    instructions = 1

    i = 0

    while True:
        num_substrings = math.floor(len(barcode) / instructions)

        char = "?"

        for j in range(num_substrings):
            try:
                if barcode[i + (j * instructions)] != "?" and char == "?":
                    char = barcode[i + (j * instructions)]
                
                if barcode[i + (j * instructions)] == char or barcode[i + (j * instructions)] == "?":
                    continue
                else:
                    i = 0
                    instructions += 1
                    break
            except IndexError:
                break

        if barcode[i] == barcode[i % instructions] or barcode[i] == "?" or barcode[i % instructions] == "?":
            i += 1
        else:
            i = 0
            instructions += 1
        
        if i >= len(barcode):
            break

    return instructions

print(part2(data))