nums = [-1,0,3,5,9,12]
target = 9
left = 0
right = len(nums) - 1
mid = int((left+right)/2)
while right > left:
    if target == nums[mid]:
        print(mid)
    elif target > nums[mid]:
        left = mid+1
    else:
        right = mid - 1