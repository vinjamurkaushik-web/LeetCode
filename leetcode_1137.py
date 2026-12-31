n = 25
l = [0,1,1]
sum = 0
for i in range(3,n+1):
    sum = l[-1] + l[-2] + l[-3]
    l.append(sum)

print(l)
