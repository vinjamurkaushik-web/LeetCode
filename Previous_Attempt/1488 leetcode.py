def avoidflood(rains):
    unique = []
    output = []
    extras = []
    v = []

    for n in range(len(rains)):
        if rains[n] not in unique:
            unique.append(rains[n])
        else:
            extras.append(rains[n])

    if len(unique) == len(rains):
        for i in range(len(unique)):
            v.append(-1)
    else:        
        for i in range(len(rains)):
            if(rains[i] != 0):
                output.append(rains[i])
                if(len(output) == len(set(output))):
                    v.append(-1)
                else:
                    break
            elif (rains[i] == 0):
                common = list(set(output)&set(extras))
                if len(common)>0:
                    v.append(common[0])
                    output.remove(common[0])
                else:
                    v.append(1)
    #print(extras)
    if len(v) == len(rains):
        return v
    else:
        return []
    #print(unique)
print(avoidflood([69,0,0,0,69]))