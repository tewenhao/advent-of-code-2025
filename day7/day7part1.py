"""
idea: have a tracker to show splits, and an array to track the columns with beams currently, then just simulate
"""

with open("day7/day7input.txt", 'r') as file:
    lines = [line.strip() for line in file.readlines()]
    
    num_splits = 0
    curr_beams = [False for _ in range(len(lines[0]))]
    next_beams = [False for _ in range(len(lines[0]))]

    # initialise beam array at position with S
    curr_beams[lines[0].index('S')] = True

    for i in range(1, len(lines)):
        for j in range(len(lines[i])):
            if curr_beams[j] == True:
                if lines[i][j] == '^':
                    num_splits += 1
                    if j - 1 >= 0: next_beams[j - 1] = True
                    if j + 1 < len(next_beams): next_beams[j + 1] = True
                else:
                    next_beams[j] = True
            
        curr_beams = next_beams
        next_beams = [False for _ in range(len(lines[0]))]
        
    print(num_splits)