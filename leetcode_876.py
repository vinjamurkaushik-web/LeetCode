

def middle_node(self,head):
    temp = head
    lenght = 0
    while self.temp is not None:
        temp = temp.next
        length += 1
    if lenght %2 == 0:
        for i in range(length/2):
            temp = temp.next
    else:
        temp = head
        for i in range(length//2 +1):
            temp = temp.next

def middle_node(self,head):
    temp = head
    fast_temp = head
    while fast_temp is not None:
        temp = temp.next
        if fast_temp.next is not None and fast_temp.next.next is not None:
            fast_temp = fast_temp.next.next
        else:
            fast_temp= fast_temp.next
    return temp



#1   2    3    4    5    6    7    8