'''def waterarea(s):
    area = 1
    max = 1
    for i in range(0,len(s)):
        for j in range(i+1,len(s)):
            if s[i]<=s[j]:
                area = s[i]*(j-i)
            else:
                area = s[j]*(j-i)    
            if area>max:
                max = area
    return max

s = [1,8,6,2,5,4,8,3,7]
print(waterarea(s))'''


s = [1,1]
left = 0
right = len(s)-1
area = 0
max_area =0 
while left<right:
    area = min(s[left],s[right])*(right-left)
    if max_area <area:
        max_area = area
    if s[left] <= s[right]:
        left +=1
    elif s[right] < s[left]:
        right -=1
print(max_area)
    