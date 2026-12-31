points = [[3,2],[-2,2]]
time = 0
def upward_slope(first,second,time):
    length = len(first)
    l = []
    for i in range(length):
        diff = second[i] - first[i]
        if diff >= 1:
            l.append(first[i] + 1)
    if len(l) == length:
        time +=1
        return upward_slope(l,second,time)
    if len(l) == 0:
        return time
    zero_index = abs(second[0] - first[0])
    first_index = abs(second[1] - first[1])
    time += max(zero_index,first_index)
    return time


def downward_slope(first, second,time):
    length = len(first)
    l = []
    for i in range(length):
        diff = first[i] - second[i]
        if diff >= 1:
            l.append(first[i] - 1)
    if len(l) == length:
        time +=1
        return downward_slope(l,second,time)
    if len(l) == 0:
        return time
    zero_index = abs(second[0] - first[0])
    first_index = abs(second[1] - first[1])
    time += max(zero_index,first_index)

    return time
           
           
for i in range(len(points)-1):
        j = i+1
        second = points[j]
        first = points[i]
       
        if first[0]> second[0] and second[1] > first[1]:
            time += upward_slope(points[i],points[j],0)
       
        elif second[1] < first[1] and first[0] > second[0] :
            time += downward_slope(points[i],points[j],0)
        else:
            time += max(abs(second[0] - first[0]), abs(second[1] - first[1]))
       
print(time)