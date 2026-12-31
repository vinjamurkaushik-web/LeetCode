s = "abcabcbb"
max = 1
left = 0
right = left+1
count = 1
while right < len(s):
    if s[left] != s[right]:
        right +=1
        count +=1
        if max<count:
            max = count
    else:
        left +=1
        if left>right:
            right = left+1
        print(count)
        print("Left ",left)
        print("Right ",right)
        count = count-1

