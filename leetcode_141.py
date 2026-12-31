def hasCycle(self,head):
    temp = head
    fast_temp = head
    while fast_temp is not None:
        temp = temp.next
        if fast_temp.next is not None and fast_temp.next.next is not None:
            fast_temp = fast_temp.next.next
        else:
            return False
        if temp == fast_temp:
            return True







# 1 2 3 4 5 3 4 5 3 4 5 3 4 5 3 4 5 
