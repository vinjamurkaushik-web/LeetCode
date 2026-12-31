def minCost(colors, neededTime):
    sum = 0
    for j in range(len(colors)-1):
        if colors[j] == colors[j+1]:
            if neededTime[j] <= neededTime[j+1]:
                sum = sum+ neededTime[j]

            else:
                sum += neededTime[j+1]
                neededTime[j+1] = neededTime[j]

    return sum
print(minCost("aabaa",[1,2,3,4,1]))
