'''def left_check(nest,curr):
    while curr > 0:
        curr -=1
        if curr < 0:    
            break
        if(nest[curr] > 0):
            nest[curr] -= 1
            right_check(nest,curr)
    return nest

def right_check(nest,curr):
    while curr < len(nest):
        curr +=1
        if curr == len(nest) :    
            break
        if(nest[curr] > 0):
            nest[curr] -= 1
            left_check(nest,curr)
    return nest


nums = [2,3,4,0,4,1,0]
count = 0
for curr in range(len(nums)):
    if nums[curr] == 0:
        left = left_check(nums.copy(),curr)
        if set(left) == {0}:
            count +=1
        
        right = right_check(nums.copy(),curr)
        if set(right) == {0}:
            count += 1
        
print(count) '''
def left_check(nest, curr):
# Move only left, no back-and-forth recursion
    while curr > 0:
        curr -= 1
        if nest[curr] > 0:
            nest[curr] -= 1
        if nest[curr] == 0:
            continue
    return nest

def right_check(nest, curr):
# Move only right, no back-and-forth recursion
    while curr < len(nest) - 1:
        curr += 1
        if nest[curr] > 0:
            nest[curr] -= 1
        if nest[curr] == 0:
            continue
    return nest
nums = [2,3,4,0,4,1,0]
count = 0
for curr in range(len(nums)):
    if nums[curr] == 0:
        left = left_check(nums[:], curr)
        if sum(left) == 0:
            count += 1

        right = right_check(nums[:], curr)
        if sum(right) == 0:
            count += 1

print(count)
