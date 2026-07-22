"""
idea:

1. first compress the grid (translate all the points so the numbers aren't as huge...)
2. for each pair of points, check if the rectangle is in the green/red shape
"""

with open("day9/day9input2.txt", 'r') as file:
    lines = file.readlines()
    points = []
    min_x = float('inf')
    min_y = float('inf')

    for line in lines:
        x, y = map(int, line.strip().split(','))
        min_x = min(min_x, x)
        min_y = min(min_y, y)
        points.append((x, y))

    points = [(x - min_x, y - min_y) for x, y in points]
    