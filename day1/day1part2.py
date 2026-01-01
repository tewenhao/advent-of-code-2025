"""
Possible cases:

1. don't start on 0, don't end on 0.
2. don't start on 0, end on 0.
3. start on 0, don't end on 0.
4. start on 0, end on 0.
"""

cnt = 0
dial = 50

with open('day1/day1input.txt', 'r') as file:
    lines = file.readlines()
    
    for line in lines:
        direction = line[0]
        extent = int(line[1:])

        # every 100 numbers we rotate around once and return back to original position
        # this MUST pass by 0 once per round
        cnt += extent // 100
        extent %= 100

        # need to have movement to increase count
        # no movement means can move on to next rotation
        if extent != 0:
            # extent here must be between 0 (exclusive) and 100 (exclusive)

            new_dial = dial + extent if direction == 'R' else dial - extent

            # factor in start at 0 but don't end on 0 case, esp for negative turns
            # since if we started at 0 then it is impossible to reach 0 again given
            # that `extent` is now scaled to be between 0 to 99
            if dial != 0:
                cnt += (new_dial <= 0 or new_dial >= 100)
            
            dial = new_dial % 100

            # for debugging
            # print(cnt)
            # print(dial)
        
print(cnt)