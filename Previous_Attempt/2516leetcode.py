def maximum_count(string,k):
    l1 = list(string)
    l2 = l1[::-1]
    max_val = 1
    repeat = 0
    count = 0
    repeat_val = 0
    maximum = 1
    count_val = 0
    for j in range(len(l1)-1):
        if l1[j] == l1[j+1]:
            repeat = repeat +1
        else:
            repeat = 0
        if repeat ==k:
            break
        max_val = max_val +1
        if count<max_val:
            count = max_val

    for j in range(len(l2)-1):
        if l2[j] == l2[j+1]:
            repeat_val = repeat_val +1
        else:
            repeat_val = 0
        if repeat_val ==k:
            break
        maximum = maximum +1
        if count_val<maximum:
            count_val = maximum
    if k > len(l1):
        return -1
    return max(count,count_val)
print(maximum_count("abcaabccaaa",3))


        
        



