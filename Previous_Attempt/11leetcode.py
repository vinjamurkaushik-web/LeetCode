def maxArea(height):
    area = 0
    max_area = 0
    for i in range(len(height)):
            for j in range(i+1,len(height)):
                l = min(height[i],height[j])
                area = l*(j-i)
                if(area > max_area):
                    max_area = area
    return max_area

print(maxArea([1,8,6,2,5,4,8,3,7]))
