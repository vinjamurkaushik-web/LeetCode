'''def find(nums,k):
    sum_arr = []
    sum = 0
    if len(set(nums)) - len(nums) == 0:
        return False
    left = 0
    right = 1
    while left < len(nums)-1:
        if nums[left] == nums[right] and right - left <= k:
            return True
        elif right - left >= k:
            left += 1
            right = left +1
        elif right == len(nums)-1 and left < len(nums) - 1:
            left +=1
            right = left+1
        else:
            right+=1
    return False

print(find(nums = [1,2,3,4,5,6,7,8,9,9],k = 3))'''

def find(nums,k):
    adder = {}

    for index, i in enumerate(nums):

        if i in adder:
            if index - adder[i] <= k:
                return True

        adder[i] = index

    return False

print(find(nums = [1,0,1,1,0,2,2],k = 1))   