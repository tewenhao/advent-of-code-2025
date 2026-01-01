with open('day2/day2input.txt', 'r') as file:
    ranges = file.read().split(',')
    cumul = 0
    
    for rge in ranges:
        bounds = rge.split('-')
        left, right = int(bounds[0]), int(bounds[1])

        for i in range(left, right+1):
            temp = str(i)
            length = len(temp)
            
            for j in range(1, length // 2 + 1):
                if length % j == 0:
                    if temp == temp[:j] * (length // j):
                        # print(temp)
                        cumul += i
                        break
    print(cumul)