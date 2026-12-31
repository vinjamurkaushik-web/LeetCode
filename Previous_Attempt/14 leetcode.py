def longestCommonPrefix(strs):
    min_len = len(min(strs, key=len))
    k = []
    t = []
    prefix = ''
    for i in range(len(strs)):
            l = []
            s =strs[i]
            l.append(s[:min_len])
            k.append(l)
    for s in range(min_len):
        if all(strs[x][s] == strs[0][s] for x in range(len(k))):
             prefix += strs[0][s]
        else:
             break
    return f'"{prefix}"' 
print(longestCommonPrefix(["flower","flow","t"]))

