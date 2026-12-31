grid = [[1,7,3],[9,8,2],[4,5,6]]
for i in range(len(grid)-1):
    for j in range(len(grid)-1):
        if grid[i][j] < grid[i+1][j+1] and i<=int(len(grid)/2) and j<=int(len(grid)/2) :
            grid[i][j],grid[i+1][j+1] = grid[i+1][j+1],grid[i][j]
print(grid)




values = []
while True:
    x = input()
    if x == "":
        break
    values.append(int(x))

print(values)
