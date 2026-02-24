"""
idea: use the same range finding and merging algorithm as in part 1, then count range length from there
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

    count = 0
    for start, end in merged:
        # count range length
        count += len(range(start, end + 1))
    print(count)