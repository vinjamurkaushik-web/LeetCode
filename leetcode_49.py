strs = ["eat","tea","tan","ate","nat","bat"]
hasher = {}
for i in range(len(strs)):
    key = ''.join(sorted(strs[i]))
    if key not in hasher:
        hasher[key] = []
    hasher[key].append(strs[i])
print(list(hasher.values()))