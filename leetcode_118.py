'''
numRows = 1
base = [[1],[1,1]]
#print(len(base[-1]))
if numRows == 1:
    print([[1]])
elif numRows == 2:
    print([[1],[1,1]])
else:
    for i in range(numRows - 2):
        s = []
        s.append(1)
        left = 0
        right = 1
        while right< len(base[-1]):
            result = base[-1][left] + base[-1][right]
            left +=1
            right+=1
            s.append(result)
        s.append(1)
        base.append(s)
print(base)
'''

numRows = 3
base = [[1],[1,1]]
#print(len(base[-1]))
if numRows == 0:
    print([1])
elif numRows == 1:
    print([1,1])
else:
    for i in range(numRows - 2):
        s = []
        s.append(1)
        left = 0
        right = 1
        while right< len(base[-1]):
            result = base[-1][left] + base[-1][right]
            left +=1
            right+=1
            s.append(result)
        s.append(1)
        base.append(s)
print(base)
s = [1]
left = 0
right = 1
while right < len(base[-1]):
    result = base[-1][left] + base[-1][right]
    s.append(result)
    left +=1
    right +=1
s.append(1)
print(s)
