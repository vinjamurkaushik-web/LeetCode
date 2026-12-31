nums = [1,3,5,6]
target = 4
left = 0
right = len(nums) - 1
flag = 0
while left <= right:
    mid = int((left + right)/2)
    if target == nums[mid]:
        flag = 1
        print(mid)
    elif target > nums[mid]:
        left = mid+1
    else:
        right = mid - 1
if flag == 0:
    if target > nums[right]:
        print(right+1)
    elif target < nums[left] and left>0:
        print(left-1)
    elif target <nums[left] and left == 0:
        print(0)
