'''
s = "(){}[]"
left = 0
right = len(s)-1
flag = 0
new_s = ""

for i in range(len(s)):
    if s[i] == "(" or s[i] == ")":
        new_s = new_s+ "1"
    elif s[i] == "{" or s[i] == "}":
            new_s = new_s+ "2"
    if s[i] == "[" or s[i] == "]":
            new_s = new_s +"3" 

print(new_s)

while left < right and left < len(s):
    if s[left] != s[right]:
        right -=1
    elif s[left] == s[right] and (right-left)%2 == 0:
        flag = 0
        break
    elif s[left] == s[right] and (right - left)%2 != 0:
        flag = 1
        if right - left == 1:
            if left + 2 < len(s):
                left = left +2
        else:
             if left + 1 < len(s):
                left +=1
        right = len(s)-1
if flag == 1:
     print("True")
else:
     print("False")
        
'''

s = "()[]{}"
stack = []
for i in s:
    if i == "(" or i == "[" or i == "{":
        stack.append(i)
    else:
        if len(stack) >0:
            open = stack.pop()
            if i == ")" and open != "(":
                print("False")
                break
            if i == "]" and open != "[":
                print("False")
                break
            if i == "}" and open != "{":
                print("False")
                break
        else:
            print("False")
            break
if len(stack) == 0:
    print("True")
else:
    print("False")