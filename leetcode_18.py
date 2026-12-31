nums = [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]
target = 8
final = sorted(nums)
#print(final)
i = 0
j = 1
result = []
while i < len(final) - 3:
    sum = final[i] + final[j]
    
    left = j+1
    right = j+2
    while right < len(final) and left < right:
        if final[left] + final[right] == target - sum:
            s = []
            s.append(final[i])
            s.append(final[j])
            s.append(final[left])
            s.append(final[right])
            result.append(s)
            if right < len(final) - 1:
                right+=1
            else:
                left = left +1
                right = left+1
        elif final[left] + final[right] < target - sum:
            if right < len(final) - 1:
                right+=1
            else:
                left = left +1
                right = left+1
        else:
            left += 1
            right = left+1
#elif sum > target:
    
    
    if j < len(final)- 2:
        j +=1
    else:
        i+=1
        j = i+1
                
result = list(set(tuple(x) for x in result))
result = [list(x) for x in result]

print(result)











'''print(final)
first = 0
second = 1
third = 2
fourth = 3
result = []
while first < len(final) - 3 and fourth < len(final):
    if final[first] + final[second] + final[third] + final[fourth] == target:
        s = []
        s.append(final[first])
        s.append(final[second])
        s.append(final[third])
        s.append(final[fourth])
        result.append(s)
        
        if fourth < len(final):
            fourth += 1

    elif final[first] + final[second] + final[third] + final[fourth] < target:
        for i in range(second,len(final)):
            for j in range(i+1,len(final)):
                for k in range(j+1,len(final)):
                    if final[first] + final[i] + final[j] + final[k] == target:
                        s = []
                        s.append(final[first])
                        s.append(final[i])
                        s.append(final[j])
                        s.append(final[k])
                        result.append(s)
                        
        first+=1
        second+=1
        third+=1
        fourth+=1
    elif final[first] + final[second] + final[third] + final[fourth] > target:
        break
print(result)'''