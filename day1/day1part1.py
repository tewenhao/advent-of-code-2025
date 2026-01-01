cnt = 0
dial = 50

with open('day1/day1input.txt', 'r') as file:
    lines = file.readlines()
    
    for line in lines:
        direction = line[0]
        extent = int(line[1:])
        
        if direction == 'L':
            dial -= extent
        else:
            dial += extent
        
        dial %= 100
        cnt += (dial == 0)

print(cnt)