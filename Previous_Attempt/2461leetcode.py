nums = [3,5,7,9,6,54]
k = 3
max= - float('inf')
for i in range(len(nums)-k+1):
    l = []
    sum = 0
    for j in range(k):
        sum = sum + nums[i+j]
        l.append(nums[i+j])
    if len(set(l)) == k:
        if max <sum:
            max = sum
print(max)

    



