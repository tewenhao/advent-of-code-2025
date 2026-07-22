def solve_day9_part2(input_text):
    # Parse the input list of coordinates
    points = []
    for line in input_text.strip().split('\n'):
        if line.strip():
            x, y = map(int, line.replace('*', '').strip().split(','))
            points.append((x, y))
            
    # Step 1: Reconstruct the green boundary edges of the polygon
    edges = []
    n = len(points)
    for i in range(n):
        p1 = points[i]
        p2 = points[(i + 1) % n]  # Connect back to the start
        edges.append((p1, p2))

    # Step 2: Generate candidate pairs, calculating areas
    candidates = []
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            p1, p2 = points[i], points[j]
            
            min_x, max_x = min(p1[0], p2[0]), max(p1[0], p2[0])
            min_y, max_y = min(p1[1], p2[1]), max(p1[1], p2[1])
            
            # Area formula accounting for discrete, inclusive grid tiles
            area = (max_x - min_x + 1) * (max_y - min_y + 1)
            candidates.append((area, min_x, max_x, min_y, max_y))

    # Sort candidates by area in descending order
    candidates.sort(key=lambda x: x[0], reverse=True)

    # Step 3 & 4: Find the first candidate that has zero intersection violations
    for area, min_x, max_x, min_y, max_y in candidates:
        valid = True
        
        for (x1, y1), (x2, y2) in edges:
            # Check horizontal structural edges intersecting the box
            if y1 == y2:
                if min_y < y1 < max_y:
                    seg_min_x, seg_max_x = min(x1, x2), max(x1, x2)
                    if seg_max_x > min_x and seg_min_x < max_x:
                        valid = False
                        break
            # Check vertical structural edges intersecting the box
            elif x1 == x2:
                if min_x < x1 < max_x:
                    seg_min_y, seg_max_y = min(y1, y2), max(y1, y2)
                    if seg_max_y > min_y and seg_min_y < max_y:
                        valid = False
                        break
                        
        if valid:
            return area

    return 0

with open("day9/day9input.txt", 'r') as file:
    print(solve_day9_part2(file.read()))
    