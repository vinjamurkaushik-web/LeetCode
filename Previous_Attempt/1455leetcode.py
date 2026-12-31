'''def binarysrch(l1,target):
    start = 0
    end = len(l1) -1
    while start <= end: 
        mid = (start + end)/2
        if mid%2 !=0:
            mid = mid - 0.5
        if l1[mid] == target:
            return mid
        if l1[mid] < target:
            start = mid +1
        if l1[mid] > target:
            end = mid -1'''
'''string = "i love burgers"
list1 = list(string)
target = "burg"
list2 = list(target)
repeat = 0
x = 0
for j in range(len(list2)):
    for i in range(len(list1)):
        i = x
        if list2[j] == list1[i]:
            flag = 1
            repeat = repeat +1
            x = i+1
        if repeat == len(list2):
            print("true")
        else:
            repeat = 0'''
x = 0
for i in range(1,5):
    for j in range(2,8):
        if i ==4 and j == 7:
            break



