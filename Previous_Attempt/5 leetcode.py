def longestPalindrome(s):

    l = []
    if s == s[::-1]:
       return s

    else:
        for i in range(len(s)):
            for j in range(i+1,len(s)):
                if s[i:j + 1] == s[i:j + 1][::-1]:
                    l.append(s[i:j + 1])
    if len(l) != 0:
        print(l)
        longest = max(l, key=len)
        return longest
    else:
        return s[0]

print(longestPalindrome("abb"))