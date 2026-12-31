nums = [0,0,0,0]     #[-4,-1,-1,0,1,2]
nums = sorted(nums)
s = []
for i in range(len(nums)-2):
    left = i+1
    right = len(nums)-1
    l=[]
    while left <right:
        if nums[left] + nums[right] == -nums[i]:
            l.append(nums[i])
            l.append(nums[left])
            l.append(nums[right])
            if l not in s:
                s.append(l)
            l = []

            left+=1
            right-=1

        if nums[left] + nums[right] > -nums[i]:
            right -=1

        if nums[left] + nums[right] < -nums[i]:
            left +=1
print(s)