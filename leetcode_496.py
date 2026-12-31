nums1 = [4,1,2,0]
nums2 = [3,4,2,0,1]

final = []
q = 198463
for i in range(len(nums1)):
    flag = 0
    count = 0
    straight = 0
    k = []
    while q != nums1[i]:
        q = nums2.pop()
        count+=1
        
        if q == nums1[i] and count == 1:
            final.append(-1)
            straight = 1
            nums2.append(q)
            break
        k.append(q)
    q = 198463
    if straight == 0:
        for j in range(len(k)-1,-1,-1):
            if k[j] > nums1[i]:
                flag = 1
                final.append(k[j])
                break
        if flag == 0:
            final.append(-1)
        for j in range(len(k)-1,-1,-1):
            nums2.append(k[j])
print(final)




# [4,5,6,10,2]

#nums2.pop()  new = [2,10,6,5]
    

   
