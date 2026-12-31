def addTwoNumbers(self, l1, l2):
    temp1 = l1.next
    b1 = l1
    temp2 = l2.next
    b2 = l2
    len1 = 1
    len2 = 1
    while temp1 is not None:
        c1 = temp1.next
        temp1.next = b1
        b1 = temp1
        temp1 = c1
        len1 +=1
    l1.next = None
    num1 = 0
    while b1 is not None:
        num1 = num1 + b1.val*len1
        len1 -= 1
    while temp2 is not None:
        c2 = temp2.next
        temp2.next = b2
        b2 = temp2
        temp2 = c2
        len2 +=1
    l2.next = None
    while b2 is not None:
        num2 = num2+ b2.val*len2
        len2 -= 1
    sum = num1 + num2

    final = l1
    while sum != 0:
        final.val = sum%10
        final = final.next
        sum = sum//10 
    return final






# 1 2 3 4 5 6 7 
# 1 2 3