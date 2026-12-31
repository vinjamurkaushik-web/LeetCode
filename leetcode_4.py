merged_arr = []
nums1 = [1,2]
nums2 = [3,4]
len1 = len(nums1)
len2 = len(nums2)
if len1 >= len2:
    for i in range(len1):
        if i < len2:
            merged_arr.append(nums1[i])
            merged_arr.append(nums2[i])
        else:
            merged_arr.append(nums1[i])

elif len2 > len1:
    for i in range(len2):
        if i < len1:
            merged_arr.append(nums1[i])
            merged_arr.append(nums2[i])
        else:
            merged_arr.append(nums2[i])
merged_arr.sort()
if len(merged_arr)%2 != 0:
    print(merged_arr[len(merged_arr)//2])
else:
    i = merged_arr[len(merged_arr)//2]
    j = merged_arr[(len(merged_arr)//2) - 1]
    print((i+j)/2)





