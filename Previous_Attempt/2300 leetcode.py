import math
'''def successfulPairs(spells, potions, success):
    answer = []
    for i in range(len(spells)):
        count = 0
        for j in range(len(potions)):
            if spells[i]*potions[j] >= success:
                count +=1
        answer.append(count)
    return answer
print(successfulPairs([3,1,2],[8,5,8],16))'''

'''
def successfulPairs(spells, potions, success):
    valid_potions = []
    potions.sort()
    for i in range(len(spells)):
        j = 0
        count = 0
        #t = success//spells[i]
        min_potion = math.ceil(success / spells[i])
        while(j < len(potions) and min_potion > potions[j]):
            j +=1
        count = len(potions) - j
        valid_potions.append(count)

    return valid_potions
print(successfulPairs([5,1,3],[1,2,3,4,5],7))'''

spells = [5,1,3]
potions = [1,2,3,4,5]
success = 7
valid_potions = []
potions.sort()
n = len(potions)
for i in range(len(spells)):
    min_potion = (success + spells[i] - 1) // spells[i]
    left,right = 0,n-1
    while(left<=right):
        mid = (left+right)//2
        if potions[mid] < min_potion:
            left = mid+1
        else:
            right = mid-1
    count = n - left
    valid_potions.append(count)
print(valid_potions)
