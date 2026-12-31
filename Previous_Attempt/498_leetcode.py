mat = [[1,2,3],[4,5,6],[7,8,9]]
ans = []
sum = 0
reverse = 0
def no_reverse(odd):
    for i in range(len(mat)):
        for j in range(len(mat[0])):
            if i+j == sum:
                ans.append(mat[i][j])
        sum +=1
    if sum%2 == 1:
        reverse(sum)
def reverse(new_sum):
    for i in range(len(mat),-1,-1):
        for j in range(len(mat[0])):
            if i+j == sum:
                ans.append(mat[i][j])
        sum +=1



