s = "PAYPALISHIRING"
numRows = 3
lists = [[] for _ in range(numRows)]
k = []
count = 0
def forward():
    for i in range(numRows):
        if count == numRows-1:
            backward()
        else:
            for i in 