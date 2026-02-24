"""
idea: split into 2 parts. first part get all ranges (and merge ranges if possible); second part check if ingredient falls in ranges
"""

with open("day5/day5input.txt", 'r') as file:
    lines = [line.strip() for line in file.readlines()]
    
    ranges = []
    idx = 0
    
    # insert ranges
    while lines[idx] != '':
        bounds = lines[idx].split('-')
        left, right = int(bounds[0]), int(bounds[1])
        ranges.append([left, right])
        idx += 1

    # merge ranges
    ranges.sort(key=lambda x: x[0])
    merged = [ranges[0]]
    for curr_start, curr_end in ranges:
        # current range has overlap with previous range
        if curr_start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], curr_end)
        # current range start is larger than previous end: no overlap
        else:
            merged.append([curr_start, curr_end])
    
    # check if ingredients are fresh
    count = 0
    for i in range(idx + 1, len(lines)):
        food_id = int(lines[i])
        merged_idx = 0
        # so long as the current food id is larger than the start of ANY range
        # it is possible there exists a range that includes the item
        while merged_idx < len(merged) and food_id >= merged[merged_idx][0]:
            if merged[merged_idx][1] >= food_id:
                count += 1
                break
            else:
                merged_idx += 1
    print(count)