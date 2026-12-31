def totalMoney(n):
    n = 20
    sum = 0
    days = 0
    k = 0
    count = 0
    for i in range(n):
        days +=1
        if (days %8 == 0):
            k+=1
            sum = k
            days+=1
        sum = sum + 1
        count = count+sum
        
            
    return count
print(totalMoney(20))

