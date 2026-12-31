power = [7,1,6,3]

max_power_list = []
i = 0
def find_power(i):
    powers = 0
    power_list= []
    for j in range(i,len(power)):
        if power[j] not in power_list:
            powers +=power[j]
            b = [power[j]-1,power[j]-2,power[j]+1,power[j]+2]
            power_list.extend(b)
    return powers

while(i<len(power)):
    s = find_power(i)
    max_power_list.append(s)
    i+=1

print(max(max_power_list))
print(max_power_list)