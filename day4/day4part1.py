"""
idea: just brute force and check the neighbour of each paper roll
"""

def accessible(matrix, x, y):
    y_bound = len(matrix)
    x_bound = len(matrix[0])

    neighbours = 0
    delta = [(-1, -1), (-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1)]

    for dx, dy in delta:
        new_x = x + dx
        new_y = y + dy

        if new_x < 0 or new_x >= x_bound or new_y < 0 or new_y >= y_bound:
            continue
        else:
            if matrix[new_y][new_x] == '@':
                neighbours += 1
    
    return neighbours < 4

with open("day4/day4input.txt", 'r') as file:
    matrix = [line.strip() for line in file.readlines()]
    count = 0

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] == '@':
                count += accessible(matrix, j, i)
    
    print(count)