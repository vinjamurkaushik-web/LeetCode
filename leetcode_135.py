'''ratings = [1,0,2]   # 4 3 2 1 0 1
left = 0
right = 1
count_desc = 1
count_asc = 1
result = 0
flag = 0
count_ax = 0
while right < len(ratings):
    if ratings[left] > ratings[right] and flag == 0:
        flag = 1
        count_asc =1
        right +=1
        left +=1
        count_desc+=1
        result = result + count_desc
    elif ratings[left] <= ratings[right]:
        count_desc = 1
        right+=1
        left+=1
        count_asc +=1
        result = result + count_asc
    elif ratings[left] > ratings[right] and flag == 1:
        count_ax += 1
        result = result + count_ax

print(result)
    

# [4 ,3 ,2 ,1 ,0, 3, 4 ,3 ,2 ,1 ,4 ,3]'''

'''
descending run is the first set of descending approach(just like count)
ascending run is the count that starts from the valley(smallest number before)
desc_run is what comes after everything started and all
'''


ratings = [4,3,2,1,0,3,4,3,2,1]
count_descending = 1
count_asc = 1
count_desc = 1
left = 0
right = 1
flag = 0
result = 1
while right < len(ratings):
    if ratings[left] > ratings[right] :
        flag = 1
        count_descending += 1
        left +=1
        right +=1
        result = result + count_descending
    elif ratings[left] < ratings[right]:
        count_asc += 1
        result = result + count_asc
        left +=1 
        right +=1

print(result)



