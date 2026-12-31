list = [1,3,4,12]
product = 0
l =0
for i in range(len(list)):
    for j in range(len(list)-1,-1,-1):
        if(i !=j):
            product = list[i]*list[j]
            for k in range(len(list)):
                for x in range(len(list)-1,-1,-1):
                    if (k!=j and k!=i and x !=j and x!= i and x!=k):
                        if product == list[k]*list[x]:
                            l = l+1
print(l)


