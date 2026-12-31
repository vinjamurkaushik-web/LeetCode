arr  = [2,1,-1]
total_sum = sum(arr)
flag = 0
def sum_front(index):
    sum = 0
    for i in range(0,index):
        sum = sum+arr[i]
    return sum

'''def sum_back(new_sum,index):
    sum = 0
    for j in range(index+1,len(arr)):
        sum = sum+ arr[j]
    return sum'''

for k in range(len(arr)):
    sum1 = sum_front(k)
    sum2 = total_sum - arr[k] - sum1
    if(sum1 == sum2):
        flag = 1
        print(k)
if flag == 0:
    print(-1)


