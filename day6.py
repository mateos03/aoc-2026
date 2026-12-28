from aocd import data # 41*41 = 1681
import math

data = "7-8\n6-9,8\n1-4,6\n5-7,6,2\n9-2,4\n3-1\n8-3"

data = data.split("\n")

def part1(data):
    connections = {}

    for line in data:
        firstId = line[:line.find("-")]

        if firstId not in connections:
            connections[firstId] = []

        secondIds = line[line.find("-") + 1:].split(",")

        for id in secondIds:
            if id not in connections[firstId]:
                connections[firstId].append(id)
            
            if id not in connections:
                connections[id] = []
            
            if firstId not in connections[id]:
                connections[id].append(firstId)

    key = 0
    earlier_cons = []

    # Find corner number
    for x in connections:
        if len(connections[x]) == 2:
            key = x
            break

    for i in range(math.floor(math.sqrt(len(connections)) / 2)):
        original_key_cons = connections[key].copy()

        for cons in earlier_cons:
            original_key_cons.remove(cons)

        for con in connections[original_key_cons[0]]:
            if con in connections[original_key_cons[1]] and con != key:
                key = con
                break

        earlier_cons = original_key_cons
    return key

print(part1(data))

def part2(data):
    connections = {}
    
    for line in data:
        firstId = line[:line.find("-")]

        if firstId not in connections:
            connections[firstId] = []

        secondIds = line[line.find("-") + 1:].split(",")

        for id in secondIds:
            if id not in connections[firstId]:
                connections[firstId].append(id)
            
            if id not in connections:
                connections[id] = []
            
            if firstId not in connections[id]:
                connections[id].append(firstId)
    
    primary = 0
                
    # Find corner number
    for x in connections:
        if len(connections[x]) == 2:
            primary = x
            break

    row = [primary]
    placed = {primary}

    while len(row) == 1 or len(connections[row[-1]]) != 2:
        for con in connections[row[-1]]:
            if con not in placed and len(connections[con]) < 4:
                row.append(con)
                placed.add(con)
                break

    grid = [row]

    while len(placed) < len(connections):
        row = [next(con for con in connections[x] if con not in placed) for x in grid[-1]]
        placed.update(row)
        grid.append(row)

    coords = {}

    for y, row in enumerate(grid):
        for x, id in enumerate(row):
            coords[id] = (x, y)
            
    targets = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    wanted = "2026"

    for i in (False, True):
        for j in range(4):
            first = next(iter(targets))
            dx = targets[first][0] - coords[first][0]
            dy = targets[first][1] - coords[first][1]

            if all((coords[id][0] + dx, coords[id][1] + dy) == targets[id] for id in targets):
                return f"{coords[wanted][0] + dx},{coords[wanted][1] + dy}"

            # Rotate 90 degrees
            coords = {id: (-y, x) for id, (x, y) in coords.items()}

        # Flip horizontally
        coords = {id: (-x, y) for id, (x, y) in coords.items()}

print(part2(data))
