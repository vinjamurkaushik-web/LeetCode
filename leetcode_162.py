nums = [1,2,3]
left = 0
right = len(nums) -1
if len(nums) == 2:
    if nums[0] > nums[1]:
        print(nums[0])
        
    else:
        print(nums[1])
        
elif len(nums) == 1:
    print(0)

else:  
    while left <= right:
        mid = (left + right)//2
        if mid +1 < len(nums) and mid-1>=0:
            
            if nums[mid] > nums[mid+1] and nums[mid] > nums[mid-1]:
                print(mid)
                break
            
            elif nums[mid] > nums[mid+1]:
                right = mid
            elif nums[mid] > nums[mid-1]:
                left = mid+1
            
            else:
                right = mid
        elif mid == 0:
            print(0)
            break
        elif mid == len(nums) -1:
            print(len(nums) - 1)
            break
        elif left == right:
            print(right)
            break
        

    '''
    nums = [12, 10, 9, 3, 4, 5, 6]

    '''