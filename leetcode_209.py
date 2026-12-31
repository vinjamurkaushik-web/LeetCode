target = 4
nums = [1,4,4]
s = []
left = 0
right = 0
sum = 0
min = float('inf')
counter=0
while right < len(nums) or sum >= target:    #right < len(nums)  and
    if sum < target and right<len(nums):
        sum = sum+ nums[right]
        s.append(nums[right])
        counter +=1
        right +=1
        if left == len(nums):
            break
        

    elif sum >= target:
        left +=1
        sum = sum - nums[left-1]
        if min>counter:
            min = counter
        #print(counter)
        counter -=1
        #print(s)
        s.remove(nums[left-1])
        if left == len(nums):
            break
print('*',min)


