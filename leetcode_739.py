'''temperatures = [73,74,75,71,69,72,76,73]
final = []
for i in range(len(temperatures)):
    count = 1
    flag = 0
    for j in range(i+1,len(temperatures)):
        if temperatures[i] < temperatures[j]:
            final.append(count)
            flag = 1
            break
        count +=1
    if flag == 0:
        final.append(0)
print(final)'''



temperatures = [73,74,75,71,69,72,76,73]

'''
stack = []
final = []
for i in range(len(temperatures)):
    if len(stack) == 0:
        stack.append(temperatures[i])
    else:
        count = 0
        while len(stack) != 0 and stack[-1] < temperatures[i] :            # [75,72]
            stack.pop()
            if len(stack) > 0:
                index = len(stack)
                count +=1
                final[index] = count
        stack.append(temperatures[i])

print(final)

'''

stack = []
temperatures = [73,74,75,71,69,72,76,73]
final = [0] * len(temperatures)

for i in range(len(temperatures)):
    while stack and temperatures[stack[-1]] < temperatures[i]:
        index = stack.pop()
        final[index] = i - index

    stack.append(i)

print(final)





