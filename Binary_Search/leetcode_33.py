nums = [5,1,2,3,4]  #[0,1,2,4,5,6,7]  #[3,1]
target = 1  #5 
left = 0
right = len(nums) -1
while left <= right:
    mid = (left + right)//2
    if nums[left] <= nums[right] and nums[mid] >= target:
        if nums[mid] == target:
            print(mid)
            break
        right = mid-1
    elif nums[left] <= nums[right] and nums[mid] < target:
        left = mid +1
    elif nums[left] > nums[right] and target>= nums[left]:
        if target == nums[mid]:
            print(mid)
            break
        elif nums[mid] > nums[left] and target > nums[mid]:
            left = mid+1
        else:
            right = mid-1
    elif nums[left] > nums[right] and target <= nums[right]:
        if target == nums[mid]:
            print(mid)
            break
        elif nums[mid] < nums[right] and target<nums[mid]:
            right = mid - 1
        else:
            left = mid+1
    else:
        print(-1)
        break
    
        
    
