s = "abaa*"
modify = ''
flag = 0
for i in range(len(s)-1):
    if s[i] != '*':
        modify += s[i]
    else:
        flag = 1
if flag == 0:
    dummy = 'abcdefghijklmnopqrstuvwxyz'
    l1 = list(modify)
    del l1[len(l1)-1]
    k = []
    for i in l1:
        for j in range (len(dummy)):
            if i == dummy[j]:
                k.append(j)
    new_str = ''
    k.sort()
    for i in k:
        new_str += dummy[i]
    print(new_str)
else:
    new_str = s
    print(s)
