nums = [5,6,0,1,2,3,4]
left = 0
right = len(nums)-1
while left<=right:
    mid = (left +right)//2
    if nums[left] > nums[right] and nums[mid] >= nums[left]:
        left = mid +1
    elif nums[left] > nums[right] and nums[mid]<= nums[left]:
        right = mid
    elif nums[left] <= nums[right]:
        print(nums[left])
        break
    


'''
[5,6,0,1,2,3,4], left > right, mid > left

[7,3,4,5,6]
'''