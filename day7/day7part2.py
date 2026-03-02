"""
idea: simulate the beam path with a recursive function, then at the end of the path return 1, since we are interested in number of possible paths?
"""

with open("day7/day7input.txt", 'r') as file:
    lines = [line.strip() for line in file.readlines()]

    memo = {}

    m = len(lines[0])
    n = len(lines)

    def count_paths(lines, m, n, i, j):
        # visited (i, j) before
        if (i, j) in memo:
            return memo[(i, j)]
        
        # reached the end of the array
        if i >= n - 1:
            memo[(i, j)] = 1
    
        # split beam
        elif lines[i + 1][j] == '^':
            if 0 < j < m - 1:
                memo[(i, j)] = count_paths(lines, m, n, i + 1, j - 1) + count_paths(lines, m, n, i + 1, j + 1)
            elif j == 0:
                memo[(i, j)] = count_paths(lines, m, n, i + 1, 1)
            else:
                memo[(i, j)] = count_paths(lines, m, n, i + 1, m - 2)
        
        # beam continues downward
        else:
            memo[(i, j)] = count_paths(lines, m, n, i + 1, j)
        
        return memo[(i, j)]
    
    print(count_paths(lines, m, n, 0, lines[0].index('S')))