'''import math
piles = [60,11,23,4,20]
h = 6
piles.sort()
left = 0
right = len(piles)-1
while left <= right:
    count = 1
    mid = (left + right)//2
    count += mid
    check = mid
    while check < right:
        if piles[math.ceil((check + right)/2)] <= (piles[mid]*2):
            count += (math.ceil((check + right)/2) - check) *2
        else:
            s = math.ceil(piles[math.ceil((check + right)/2)]/piles[mid])
            count += s
        check = math.ceil((check + right)/2) 
    print(count)
    if count > h:
        left = mid+1
    elif count < h and left!= right:
        right = mid-1
    else:
        print(count)
        break
'''
'''
[30,11,23,4,20], h = 5    
[30,11,23,4,20], h = 6     [4,11,20,23,60] h = 6



max = 30
max//2 = 15
'''



'''
import math
piles = [30,11,23,4,20]
h = 6
max_element = max(piles)
count = 0
mid = max_element//2
s = mid
while count!=h:
    count = 0
    for i in range(len(piles)):
        count += math.ceil(piles[i]/mid)
    if count!=h:
        s = mid
    if count>h:
        mid = math.ceil((mid+max_element)/2)
    elif count < h:
        mid = mid//2

if mid == s:
    count = 0
    while count != h:
        mid = mid-1
        count = 0
        for i in range(len(piles)):
            count += math.ceil(piles[i]/mid)
    print(mid)
elif mid >s:
    while mid>s:
        mid = mid-1
        count = 0
        for i in range(len(piles)):
            count += math.ceil(piles[i]/mid) 
        if count != h:
            mid +=1
            break
    print(mid)
'''


import math

piles = [30, 11, 23, 4, 20]
h = 8

max_element = max(piles)
left = 1
right = max_element

while left < right:
    mid = (left + right) // 2
    count = 0

    for i in range(len(piles)):
        count += math.ceil(piles[i] / mid)

    if count > h:
        left = mid + 1
    else:
        right = mid

print(left)

   
            

    