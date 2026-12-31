nums= [1,1,2,3,4]
if not nums:
    print([])

nums.sort()  # make sure array is sorted
write_index = 1  # index to write next unique element

for i in range(1, len(nums)):
    if nums[i] != nums[i-1]:
        nums[write_index] = nums[i]
        write_index += 1

print(write_index)