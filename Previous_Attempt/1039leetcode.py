values = [1,3,1,4,1,5]
min_score = 0
for i in range(len(values)):
    score = 0
    l = []
    for k in range(len(values)-1):
        if k != i:
            score = score + values[i]*values[k]*values[k+1]
    l.append(score)
    print(l)
