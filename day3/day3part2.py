"""
Idea: at every point either choose to take or don't take, then come up with highest number i suppose
"""

def solver(base_str, curr_str, num_left, index):
    if num_left == 0:
        return int(curr_str)
    elif index >= len(base_str):
        return -1
    else:
        # either take current string or don't take
        return max(
            solver(base_str, curr_str, num_left, index + 1),
            solver(base_str, curr_str + base_str[index], num_left - 1, index + 1)
        )

def solver_plus(base_str, index, num_left):
    """idea is if we have to build a string of length `num_left` with a string of numbers right of a current index
    we can just find the best string from that, and whatever string we have before this index does not matter
    
    so we essentially want to return the best possible suffix"""
    if num_left == 0:
        return ""
    elif index > len(base_str) - num_left:
        return ""
    elif suffix_store.get((index, num_left), "") != "":
        return suffix_store.get((index, num_left), "")
    else:
        suffix_store[(index, num_left)] = max(
            solver_plus(base_str, index + 1, num_left),
            base_str[index] + solver_plus(base_str, index + 1, num_left - 1)
        )
        return suffix_store[((index, num_left))]
    
with open("day3/day3input.txt", 'r') as file:
    lines = file.readlines()
    cumul = 0

    for line in lines:
        line = line.strip()
        suffix_store = {}
        cumul += int(solver_plus(line, 0, 12))
    
    print(cumul)