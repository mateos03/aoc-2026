from aocd import data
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
        original_key_cons = connections[key]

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
    