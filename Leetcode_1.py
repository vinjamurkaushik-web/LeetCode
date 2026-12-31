nums = [10, 4, 6, 2, 9]    #[2,4,6,9,10]
target = 12
new_num = sorted(nums)
left = 0
right = len(nums)-1
flag = 0
s =[]
while left<right:
    if new_num[left] + new_num[right] == target:
        flag =1
        break
    elif new_num[left] + new_num[right] > target:
        right = right -1
    else:
        left = left+1

if flag == 1:
    for i in range(len(nums)):
        if nums[i] == new_num[left] or nums[i] == new_num[right]:
            s.append(i)
            if len(s) == 2:
                break
print(s)