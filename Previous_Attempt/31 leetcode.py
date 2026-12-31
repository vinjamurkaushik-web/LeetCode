nums = [1,2,3]
l = []
v = []
for i in range(len(nums)-1,1,-1):
    if nums[i] <nums[i-1]:
        l.append(nums[i])
    else:
        l.append(nums[i])
        s = min(l)
        h = l.index(s)
        d = i-1
        c = nums[d]
        nums[d] = s
        break
for j in range(d+1):
    v.append(nums[j])
l[h] = c
v.extend(l)

print(v)
