s = "0P"

new_s = ""

for i in range(len(s)):

    if 65 <= ord(s[i]) <= 90:
        new_s += chr(ord(s[i]) + 32)

    elif 97 <= ord(s[i]) <= 122:
        new_s += s[i]
    elif 48 <= ord(s[i]) <= 57:
        new_s += s[i]

left = 0
flag = 0
right = len(new_s) -1
while left<=right:
    if new_s[left] == new_s[right]:
        left +=1
        right -= 1
    else:
        flag=1
        break
if flag == 1:
    print("False")
else:
    print("True")