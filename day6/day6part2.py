"""
https://www.reddit.com/r/adventofcode/comments/1pfhg5t/2025_day_6_part_2_visualization_for_the_sample/

visualiser really helps
"""
import operator

with open("day6/day6input.txt", 'r') as file:
    lines = file.readlines()
    lines = [lines[-1]] + lines[:-1]

    op_map = {
        '+': operator.add,
        '*': operator.mul
    }
    initial_val = {
        '+': 0,
        '*': 1
    }

    # add buffer column at the end of each string
    # so that the final set of calculations can be done
    for i in range(len(lines)):
        lines[i] += ' '

    # initialise final answer variable
    answer = 0

    # initialise per-problem variables
    # cannot initialise within loop as we need this to be tracked
    # per problem, which spans multiple loops
    op = None
    buffer = ""
    result = 0

    for j in range(len(lines[0])):
        for i in range(len(lines)):
            if lines[i][j] == '+' or lines[i][j] == '*':
                op = op_map[lines[i][j]]
                result = initial_val[lines[i][j]]

            elif lines[i][j].isdigit():
                buffer += lines[i][j]

        # empty column - end of problem
        if buffer == "":
            answer += result
            op = None
            result = 0
        else:
            result = op(result, int(buffer))
            buffer = ""
    
    print(answer)