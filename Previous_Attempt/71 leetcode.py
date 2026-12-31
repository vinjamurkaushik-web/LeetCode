'''def simplifyPath(path):
    list_path = []
    s = ''
    for i in path:
        if i == "/":
            if s != '':
                list_path.append(s)
            list_path.append('/')
            s = ''
        else:
            s +=i
    if s != '':
        list_path.append(s)
    print(list_path)
    j = 0
    while j < len(list_path):
        if list_path[j] == '..' :
            if j>=2 :
                del list_path[j-2:j+1]
                j = j -3
            elif j >= 1 and list_path[j] == list_path[j-1]:       
                del list_path[j-1:j+1]
                j = j -2
            else:
                del list_path[j]
            if j < 0:
                j = 0
            continue 
            
        elif list_path[j] == '.' and list_path[j-1] == '/':
            if j >=1:
                del list_path[j]
                del list_path[j-1]
                j = j-2
            if j < 0:
                j = 0
            continue 
        elif list_path[j] == list_path[j-1] :
            del list_path[j]
            
        j+=1

    k = ''.join(list_path)
    return k

print(simplifyPath("/../"))'''

def simplifyPath(path):
    list_path = []
    s = ''

    # Build list_path (append segment BEFORE '/' and avoid empty strings)
    for ch in path:
        if ch == '/':
            if s != '':
                list_path.append(s)
            list_path.append('/')
            s = ''
        else:
            s += ch
    if s != '':
        list_path.append(s)

    j = 0
    while j < len(list_path):
        cur = list_path[j]

        # Handle '..'
        if cur == '..':
            if j >= 2 and list_path[j-1] == '/':
                # remove [prev_segment, '/', '..']
                del list_path[j-2:j+1]
                j -= 3
            elif j >= 1 and list_path[j-1] == '/':
                # at root: remove ['/', '..'] -> stay at root
                del list_path[j-1:j+1]
                j -= 2
            else:
                # relative '..' without preceding '/'
                del list_path[j]
                j -= 1
            if j < 0: j = 0
            continue

        # Handle '.'
        elif cur == '.':
            if j >= 1 and list_path[j-1] == '/':
                del list_path[j-1:j+1]  # remove ['/', '.']
                j -= 2
            else:
                del list_path[j]        # lone '.' in relative part
                j -= 1
            if j < 0: j = 0
            continue

        # Collapse duplicate slashes
        elif cur == '/' and j >= 1 and list_path[j-1] == '/':
            del list_path[j]
            j -= 1
            if j < 0: j = 0
            continue

        j += 1

    k = ''.join(list_path)
    if k == '':
        k = '/'
    if len(k) > 1 and k.endswith('/'):
        k = k[:-1]

    return k

# Test
print(simplifyPath("/../"))  # -> "/"


        
