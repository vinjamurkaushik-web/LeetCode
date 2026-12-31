def multiply(num1, num2):
    n1 = 0
    n2 = 0
    for i in num1[:]:
        digit1 = ord(i) - ord('0')
        n1 = n1*10 + digit1
    for j in num2[:]:
        digit2 = ord(j) - ord('0')
        n2 = n2*10 + digit2
    l = n1*n2
    chars = []
    while(l>=1):
        new_digits = l%10
        l = l//10
        chars.append(new_digits)
    
    set_digits= "0123456789"
    s = ""
    
    for d in chars:
        s += set_digits[d]
    return s

print(multiply("23","36"))