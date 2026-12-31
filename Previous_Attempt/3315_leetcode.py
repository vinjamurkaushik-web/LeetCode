nums = [11,13,31]
'''ans = []
def bit_answer(num):
    for j in range(0,num):
        if (j | j+1) == num:
            return j
    return -1



for i in range(len(nums)):
    k = bit_answer(nums[i])
    ans.append(k)
print(ans)'''
nums = [2,3,5,7]
ans = []
count = 0
for i in range(len(nums)):
    count +=1
    for j in range(nums[i],-1,-1):
        if (j|j-1) == nums[i] :
            ans.append(j-1)
            break
    if len(ans) != count:
        ans.append(-1)
print(ans)
    



