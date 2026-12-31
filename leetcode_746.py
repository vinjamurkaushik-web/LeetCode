cost = [1,100,1,1,1,100,1,1,100,1]
dynamic = []
dynamic.append(cost[0])
dynamic.append(cost[1])
for i in range(2,len(cost)):
        curr = min(dynamic[i-1],dynamic[i-2]) + cost[i]
        dynamic.append(curr)
print(dynamic)
print(min(dynamic[len(dynamic)-1], dynamic[len(dynamic)-2]))

prev1 = cost[1]
prev2 = cost[0]

for i in range(2,len(cost)):
    curr = min(prev1,prev2) + cost[i]
    prev2 = prev1
    prev1 = curr
print(min(prev1,prev2))