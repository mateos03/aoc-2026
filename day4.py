from aocd import data

data = "rgbrgbrgbr\n?rv"

data = data.split("\n")

usable_chars = ["r", "o", "y", "g", "b", "v"]

def elligible_code(barcode, instructions):
    i = 0
    j = 0
    
    while i < len(barcode):
        if barcode[i] == instructions[j] or barcode[i] == "?":
            i += 1
            j += 1
            
            if j >= len(instructions):
                j = 0

            continue
        else:
            return False
    
    return True

def part1(data):

    result = 0

    for barcode in data:
        if barcode.find("?" * len(barcode)) != -1:
            result += 1

        instructions = []

        


    return result

print(f"Result: {part1(data)}")



