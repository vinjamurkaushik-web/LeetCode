'''s = "aaaabbbbab"
t = "bbbbaaaaab"
count1 = {}
count2 = {}
for char in s:
    count1[char] = count1.get(char,0) + 1
for char in t:
    count2[char] = count2.get(char,0) + 1
print(count1)
print(count2)'''

def compare(s, t):
    if len(set(s)) != len(set(t)):
        return False

    s1 = {}
    t1 = {}

    for i in s:
        s1[i] = s1.get(i, 0) + 1

    for j in t:
        t1[j] = t1.get(j, 0) + 1

    if len(s1) != len(t1):
        return False
    l1 = []
    l2 = []
    for i in s1.values():
        l1.append(i)
    for i in t1.values():
        l2.append(i)
    if l1 != l2:
        return False

    if len(s) == 1 and len(t) == 1:
        return True

    left = 0
    right = 1
    consecutive1 = []

    while right < len(s):
        if s[left] == s[right]:
            right += 1
        else:
            consecutive1.append(right)
            left = right
            right += 1
    consecutive1.append(len(s))

    left = 0
    right = 1
    consecutive2 = []

    while right < len(t):
        if t[left] == t[right]:
            right += 1
        else:
            consecutive2.append(right)
            left = right
            right += 1
    consecutive2.append(len(t))
    print(consecutive2)
    print(consecutive1)

    if consecutive1 != consecutive2:
        return False

    return True


# Test cases
print(compare("abc", "xyz"))
print(compare("abcdefghijklmnopqrstuvwxyzva", "abcdefghijklmnopqrstuvwxyzck"))