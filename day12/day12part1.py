"""
apparently can cheese because actual input is nice enough so you just need to check
if area is large enough to hold the presents

presents are all within 3x3 grids, so cheese and check whether the total area of the
presents is able to fit all the entire 3x3 gridss
"""

with open("day12/day12input.txt", 'r') as file:
    lines = file.readlines()
    answer = 0

    for line in lines:
        size, _, num_pres = line.strip().partition(':')
        
        size = size.split('x')
        area = int(size[0]) * int(size[1])
    
        total_pres = sum(
            map(lambda x: int(x), num_pres.strip().split(' '))
        )

        answer += (3 * 3 * total_pres <= area)

print(answer)