def Threesum(nums):
    
    nums.sort() #-1,-1,0,1,2,4
    l = []
    for i in range(len(nums)):
        count = 1
        for j in range(i+1,len(nums)):
            s = j+count
            if s <len(nums):
                if nums[i] + nums[j] + nums[s] == 0:
                    l.append([nums[i],nums[j],nums[s]])
                count = count+1
    
    lst_no_dup = list(set(map(tuple, l)))
    lst_no_dup = [list(x) for x in set(map(tuple, l))]

    return lst_no_dup
print(Threesum([1,0,2,-1,-1,4]))