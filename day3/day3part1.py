"""
Idea: go from back to front of bank, then track largest seen battery thus far for each index going from right to left (other than itself)
"""

with open("day3/day3input.txt", 'r') as file:
    lines = file.readlines()
    cumul = 0

    for line in lines:
        line = line.strip()
        max_seen_arr = [0] * (len(line) - 1)
        max_seen = 0
        
        for i in range(len(line) - 1, 0, -1):
            max_seen = max(max_seen, int(line[i]))
            max_seen_arr[len(line) - 1 - i] = max_seen
        
        max_seen_arr = max_seen_arr[::-1]
        max_battery = 0

        for i in range(len(max_seen_arr)):
            max_battery = max(max_battery, int(line[i]) * 10 + max_seen_arr[i])
        
        cumul += max_battery

    print(cumul)