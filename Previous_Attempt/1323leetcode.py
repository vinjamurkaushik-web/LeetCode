num = 9999
num_str = str(num)
l1 = list(num_str)
max = num
conv_num = 0
for i in range(len(l1)):
    if l1[i] == '6':
        l1[i] = '9'
        result = "".join(l1)
        conv_num = int(result)
    if(max <= conv_num):
        max = conv_num
    l1 = list(num_str)
print(max)