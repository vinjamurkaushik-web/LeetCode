def mergeTwoLists(self,list1,list2):
    #list1 = [1,2,4]    list2 = [1,3,4,5]
    temp1 = list1
    temp2 = list2
    s = list1
    if temp1 is None and temp2 is not None:
        connect = temp2
        result = temp2
        temp2 = temp2.next

    elif temp1 is not None and temp2 is None:
        connect = temp1
        result = temp1
        temp1 = temp1.next
    elif temp1 is not None and temp2 is not None:
        if temp1.val <= temp2.val:
            connect = temp1
            result = temp1
            temp1 = temp1.next
        else:
            connect = temp2
            result = temp2
            temp2 = temp2.next
    elif temp1 is None and temp2 is None:
        result = temp1
    while temp1 is not None or temp2 is not None:
        if temp1 is not None and temp2 is not None:
            if temp1.val <= temp2.val:
                s = temp1
                connect.next = s
                connect = s
                temp1 = temp1.next
            else:
                s = temp2
                connect.next = s
                connect = s
                temp2 = temp2.next
        if temp1 is None and temp2 is not None:
            s = temp2
            connect.next = s
            connect = s
            temp2 = temp2.next
        elif temp1 is not None and temp2 is None:
            s = temp1
            connect.next = s
            connect = s
            temp1 = temp1.next
    return result

#s -> 1 next s->2 next s->2