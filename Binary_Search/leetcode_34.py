nums = [5,7,7,7,7,7,7,7,7,7,7,7,7,7,7,8,8,8,8,8,8,10,11]
target = 8
left = 0
right = len(nums)-1
s = []
flag1 = 0
flag2 = 0
while left < right:
    mid = (left +right)//2
    if nums[mid] == target:
        flag1 = 1
        right = mid
        break
        
    elif nums[mid] > target:
        right = mid-1
    elif nums[mid] < target:
        left = mid+1

result1 = mid


right = len(nums)-1
while left < right:
    mid = (left+right)//2
    if nums[mid] == target:
        flag2 = 1
        left = mid +1
        break
        
    elif nums[mid] > target:
        right = mid-1
    elif nums[mid] < target:
        left = mid+1

result2 = mid
if flag1 == 1 and flag2 == 1:
     print([result1,result2])

elif flag1 == 1 and flag2 == 0:
    print([result1,result1])

elif flag1 == 0 and flag2 == 1:
    print([result2,result2])
else:
    print([-1,-1])






















'''while left <= right:
    mid = ((left + right)/2)
    if mid == target:
        check_left = mid-1
        check_right = mid+1
        while nums[check_left] == target:
            check_left = mid-1
        s.append(check_left+1)
        while nums[check_right] == target:
            check_right = mid+1
        s.append(check_right-1)
        return s
    elif mid < target:
        left = mid+1
    elif mid > target:
        right = mid-1
return [-1,-1]'''



