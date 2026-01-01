with open('day2/day2input.txt', 'r') as file:
    ranges = file.read().split(',')
    cumul = 0
    
    for rge in ranges:
        bounds = rge.split('-')
        left, right = int(bounds[0]), int(bounds[1])

        for i in range(left, right+1):
            temp = str(i)
            if len(temp) % 2 == 0 and temp[:len(temp) // 2] == temp[len(temp) // 2:]:
                cumul += i
    
    print(cumul)