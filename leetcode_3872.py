nums = [9,7,5,10,1]
s = []
for i in range(len(nums)-1):
    diff = nums[i] - nums[i+1]
    s.append(diff)
print(s)
check = s[i]
max_lenght = 0
for i in range(len(s)):
    original = check
    check = s[i]
    if original == check:
        max_lenght +=1
