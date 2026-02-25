"""
straightforward enough, we just need to apply the correct operation to each list of numbers and sum the results together

transposing matrix so the operation is first decided, which might make it easier;
transposing method used here assumes that every list of numbers is of the same length i think?
"""
import operator
with open("day6/day6input.txt", 'r') as file:
    lines = [[char for char in line.split()] for line in file.readlines()][::-1]
    op_map = {
        '+': operator.add,
        '*': operator.mul
    }
    
    # transpose matrix
    # https://stackoverflow.com/questions/6473679/transpose-list-of-lists
    # applies the `list` function to each thing produced by `zip`, which `zipped` together each of the columsn
    # then type casts it back to a list
    lines = list(map(list, zip(*lines)))
    
    ans = 0

    for line in lines:
        res = 0 if line[0] == '+' else 1
        op = op_map[line[0]]
        
        for i in range(1, len(line)):
            res = op(res, int(line[i]))

        ans += res

    print(ans)