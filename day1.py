from aocd import data

data = data.split("\n")

def part1(data):
    freqOfNums = {}
    top3Nums = []

    for num in data:
        exists = freqOfNums.get(num)

        if exists:
            freqOfNums[num] += 1
        else:
            freqOfNums[num] = 1

        if num in top3Nums:
            continue

        if len(top3Nums) < 3:
            top3Nums.append(num)
            continue

        for topNum in top3Nums:
            if freqOfNums[num] > freqOfNums[topNum]:
                top3Nums.remove(topNum)
                top3Nums.append(num)
                break

    return(int(top3Nums[0]) * int(top3Nums[1]) * int(top3Nums[2]))

def part2(data):
    freqOfNums = {}
    botNums = []

    for num in data:
        exists = freqOfNums.get(num)

        if exists:
            freqOfNums[num] += 1
        else:
            freqOfNums[num] = 1
            botNums.append(num)

        for botNum in botNums:
            if num == botNum:
                continue

            if freqOfNums[num] > freqOfNums[botNum] and num in botNums and len(botNums) > 3:
                botNums.remove(num)
                break

            if freqOfNums[num] < freqOfNums[botNum] and num not in botNums:
                botNums.remove(botNum)
                botNums.append(num)

    return(int(botNums[0]) * int(botNums[1]) * int(botNums[2]))



print("Part 1: " + str(part1(data)))
print("Part 2: " + str(part2(data)))





        