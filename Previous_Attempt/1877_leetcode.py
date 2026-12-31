nums = [3,5,2,3]
s = sorted(nums)
l = []

j = len(s)-1
for i in range(int(len(s)/2)):
    l.append(s[i] + s[j])
    j -= 1
max = l[0]
for j in range(len(l)):
    if l[j] > max:
        max = l[j]
print(max)

print(max(l))