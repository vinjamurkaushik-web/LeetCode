nums = [10,6,5,8]
l = []
def lonely_num(i,digit):
    for j in range(len(nums)):
        if(j != i):
            if(nums[j] + 1 == digit or nums[j] - 1 == digit or nums[j] == digit):
                return 1
    return digit



for i in range(len(nums)):
    flag = 0
    digit = nums[i]
    k = lonely_num(i,digit)
    if k == digit:
        print(l)
    

