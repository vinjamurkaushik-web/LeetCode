def array(nums):
    l = []
    if len(nums) == 1:
        if(nums[0] >= 10):
            return nums[0]%10
        else:
            return nums[0]
    for i in range(len(nums)-1):
        s = nums[i] + nums[i+1]
        if(s>10):
            l.append(s%10)
        else:
            l.append(s)
    if(len(l) > 1):
       return array(l)
    elif len(l) == 1:
        if(l[0] >=10):
            return l[0]%10
        else:
            return l[0]
print(array([2,6,6,5,5,3,3,8,6,4,3,3,5,1,0,1,3,6,9]))
    
