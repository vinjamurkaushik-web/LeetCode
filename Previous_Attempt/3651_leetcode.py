grid = [[1,3,3],[2,5,4],[4,3,5]]
k = 2
s = 0
def teleport():



def normal():



def main(x,y):
    for i in range(x,len(grid)-1):
        for j in range(y,len(grid[0])-1):
            if grid[i+1][j+1] <= grid[i][j] and s<k:
                teleport()