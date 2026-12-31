def isPalindrome(self, head):
    arr1 = []
    arr2 = []
    temp = head
    while temp is not None:
        arr1.append(temp.val)
        temp = temp.next
    temp = head.next
    b = head
    while temp is not None:
        c = temp.next
        temp.next = b
        b = temp
        temp = c
    head.next = None
    while b is not None:
        arr2.append(b.val)
        b = b.next
    
    if arr1 == arr2:
        return True
    else:
        return False    



# Over here we converted the Linked list into an array, and did the same with the reverse of linked list.
#We compare both those arrays.

#Easier approach- since we already found the first array, just check if the array is a palindrome or not 
    