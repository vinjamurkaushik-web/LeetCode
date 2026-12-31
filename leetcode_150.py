tokens = ["4","13","5","/","+"]
#["4","13","5","/","+"]
#["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
# (9+3)

'''stack = []
result = 0
flag = 0
for i in range(len(tokens)):
    if tokens[i] == '+' or tokens[i] == '-' or tokens[i] == '*' or tokens[i] == '/':
        if len(stack) >= 2 and flag == 0:
            flag = 1
            a =  int(stack.pop())
            b = int(stack.pop())
            if tokens[i] == "+":
                result = a+b
            elif tokens[i] == "-":
                result = a-b
            elif tokens[i] == "*":
                result = a*b
            elif tokens[i] == "/":
                result = b//a
                print(result)
            
        elif len(stack) >= 1 and flag == 1:
            c = int(stack.pop())
            if tokens[i] == "+":
                result +=c
            elif tokens[i] == "-":
                result -= c
            elif tokens[i] == "*":
                result *= c
            elif tokens[i] == "/":
                result += result//c
                        


    else:
        stack.append(tokens[i])
print(result)'''

stack = []
result = 0
flag = 0
for i in range(len(tokens)):
    if tokens[i] != '+' or tokens[i] != '-' or tokens[i] != '*' or tokens[i] != '/':
        stack.append(tokens[i])
    elif len(stack) >= 2 and flag == 0:
        flag = 1
        if tokens[i] == "+":
            a = stack.pop()
            b = stack.pop()
            result = a+b
        elif tokens[i] == "-":
            a = stack.pop()
            b = stack.pop()
            result = b-a
        elif tokens[i] == "*":
            a = stack.pop()
            b = stack.pop()
            result = a*b
        elif tokens[i] == "/":
            a = stack.pop()
            b = stack.pop()
            result = b/a
            if result >0:
                result = b//a
            else:
                result = int(b/a)
        stack.append(result)
    elif len(stack)>1 and flag ==1:
        if tokens[i] == '+':
            c = stack.pop()
            d = stack.pop()
            result = c+d
        elif tokens[i] == '-':
            c = stack.pop()
            d = stack.pop()
            result = d-c
        elif tokens[i] == '*':
            c = stack.pop()
            d = stack.pop()
            result = c*d
        elif tokens[i] == '/':
            c = stack.pop()
            d = stack.pop()
            result = d/c
            if result >0:
                result = d//c
            else:
                result = int(d/c)
        stack.append(result)
    
print(stack[0])
                