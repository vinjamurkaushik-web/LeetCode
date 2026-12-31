grid =[[".","."],["Y","X"]]
total = 0
if grid[0][0] == "X":
    count_x = 1
    count_y = 0
    for j in range(len(grid[0])):
        if grid[0][j] == "Y":
            count_y +=1
            
        if grid[0][j] != "X":
            count_x +=1
        if count_x == count_y:
            total+=1
    count_x = 1
    count_y = 0
    for j in range(1,len(grid)):
        if grid[j][0] == "Y":
            count_y +=1
            
        if grid[j][0] != "X":
            count_x +=1
        if count_x == count_y:
            total+=1
print(total)