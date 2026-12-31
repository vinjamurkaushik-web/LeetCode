n = 19
s = set()
l = []
sum = 0
while len(l) == len(s):
    while n > 0:
        k = n %10
        sum = sum + k^2
        n = n//10
    if sum == 1:
        print("True")
        break
    l.append(sum)
    s.add(sum)
    n = sum
print("false")