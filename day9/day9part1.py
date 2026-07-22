"""
naive solution: do pairwise comparison and keep track of largest rectangle found.
"""

def find_area(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    return (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1)

with open("day9/day9input.txt", 'r') as file:
    lines = file.readlines()
    points = []
    for line in lines:
        x, y = map(int, line.strip().split(','))
        points.append((x, y))
    
    curr_max = -1
    for i in range(len(points)):
        for j in range(1, len(points)):
            curr_max = max(curr_max, find_area(points[i], points[j]))
    
    print(curr_max)