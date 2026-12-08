from aocd import data

data = "#######\n#######\n#######\n#######\n#######\n#######\n#######"

data = data.split("\n")

def part1(data):
    squares = 0

    for i, row in enumerate(data):
        try:
            
            firstTree = row.index("#")

            nextTree = row.index("#", firstTree + 1)
            
        except ValueError:
            continue

        while True:    
            
            # Double-try in case the go-next in except also fails due to no tree left
            try:
                try:
                    if data[i + (nextTree - firstTree)][firstTree] == "#" and data[i + (nextTree - firstTree)][nextTree] == "#":
                        squares += 1
                    
                    nextTree = row.index("#", nextTree + 1)
                
                except:
                    if firstTree == len(row)-1:
                        break
                    else:
                        firstTree = row.index("#", firstTree + 1)
                        nextTree = row.index("#", firstTree + 1)
            except:
                break   
    
    return squares         
            
print(part1(data))

def part2(data):
    squares = 0
    
    for i, row in enumerate(data):
            
        try:
            firstTree = row.index("#")
        except ValueError:
            continue
        
        j = i
        
        while True:
            try:
                try:
                    nextTree = data[j].index("#", firstTree + 1)
                except:
                    j += 1
                    if j >= len(data[0]):
                        j = i
                        firstTree = row.index("#", firstTree + 1)
                    continue
                
                while True:
                    try:
                        colDiff = j - i
                        rowDiff = nextTree - firstTree
                        
                        if firstTree - colDiff < 0:
                            raise
                        
                        if data[i + rowDiff][firstTree - colDiff] == "#" and data[j + rowDiff][nextTree - colDiff] == "#":
                            squares += 1
                        
                        nextTree = data[j].index("#", nextTree + 1)
                        
                    except ValueError:
                        j += 1
                        break
                        
                    except:
                        j = i
                        firstTree = row.index("#", firstTree + 1)
                        break
                    
            except:
                break
        
    return squares
        
print(part2(data))

