import re
import collections

def parse_input(text):
    state_string = re.search(r"\[(.*?)\]", text).group(1)
    button_strings = re.findall(r"\((.*?)\)", text)

    ideal_state = int(state_string.replace('.', '0').replace('#', '1')[::-1], 2)
    buttons = []

    for button_string in button_strings:
        nums = button_string.split(',')
        buttons.append(sum(map(lambda x: 1 << int(x), nums)))

    return ideal_state, buttons

def bfs(ideal_state, buttons):
    # idea is button pressed twice will basically mean not pressed at all
    # so we can track the current state
    # if a button is pressed twice we might have seen the current state before
    seen_states = set()

    if ideal_state == 0:
        return 0
    
    deque = collections.deque([(0, 0)])
    seen_states.add(0)

    while deque:
        curr_state, buttons_pressed = deque.popleft()

        if curr_state == ideal_state:
            return buttons_pressed

        for button in buttons:
            new_state = curr_state ^ button

            if new_state not in seen_states:
                seen_states.add(new_state)
                deque.append((new_state, buttons_pressed + 1))

with open("day10/day10input.txt", 'r') as file:
    lines = file.readlines()
    total = 0

    for line in lines:
        ideal_state, buttons = parse_input(line)
        total += bfs(ideal_state, buttons)

    print(total)