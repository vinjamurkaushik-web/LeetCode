def Triangle(triangle):
    max_perimeter = 0
    flag = 0
    perimeter=0
    triangle.sort() #[2,3,4,6]
    for i in range(len(triangle)-2):
        if(i+2 < len(triangle)):
                if triangle[i] + triangle[i+2] > triangle[i+2]:
                    perimeter = triangle[i] + triangle[i+1] + triangle[i+2]
        if perimeter>max_perimeter:
            max_perimeter= perimeter
    return max_perimeter

print(Triangle([1,2,11,10]))