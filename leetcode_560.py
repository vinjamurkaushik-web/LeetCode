nums = [-1,-1,1]
k = 0
hasher = {0:1}
result = 0
total = 0
for i in range(len(nums)):
    total += nums[i]
    result += hasher.get(total -k,0) 
    hasher[total] = hasher.get(total,0) + 1
print(result)