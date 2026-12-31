nums = [2,1,1,2]

collections = 0
money = []
money.append(nums[0])
money.append(nums[1])
money.append(nums[2] + nums[0])
for i in range(3,len(nums)):
    current_cost = max(money[i-2],money[i-3]) + nums[i]
    money.append(current_cost)
print(money)