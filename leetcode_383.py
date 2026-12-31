ransomNote = "a"
magazine = "b"
if len(ransomNote) > len(magazine):
    print("False")
counter = {}
for char in magazine:
    counter[char] = counter.get(char,0) + 1
for char in ransomNote:
    if char not in counter:
        print("False")
    counter[char] -=1 
    if counter[char] < 0:
        print("False")