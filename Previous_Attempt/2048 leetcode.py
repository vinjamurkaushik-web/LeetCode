def nextBeautifulNumber(n):
    gn = n
    flag = 1
    if(n<1):
        return 1
    while flag == 1:
        gn+=1
        x = str(gn)
        for digit in set(x):
            if(x.count(digit) == int(digit) and gn>n):
                flag = 0
            else:
                flag = 1
                break
        if(flag ==0):
            return gn
print(nextBeautifulNumber(33078))
        
    