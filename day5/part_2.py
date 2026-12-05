import itertools
import functools

import sys

# Increase the limit (e.g., to 10,000)
sys.setrecursionlimit(10000)

def b_append(num: int):
    def inner(cur: int) -> int:
        return int(str(cur)+str(num))
    return inner
        

def b_mult(num: int):
    def inner(cur: int) -> int:
        return cur * num
    return inner

def b_div(num: int):
    def inner(cur: int) -> int:
        return cur // num
    return inner

def b_replace(a: int, b: int):
    def inner(cur: int) -> int:
        return int(str(cur).replace(str(a), str(b)))
    return inner

def b_oct():
    def inner(cur: int) -> int:
        return int(format(cur, 'o'))
    return inner

def b_backspace():
    def inner(cur: int) -> int:
        if cur < 10:
            return 0
        return cur // 10
    return inner

buttons = []

with open('input.txt', 'r') as file:
    lines = file.readlines()
    line = lines[0].strip().split(' ')
    line = list(map(lambda a: a[1:-1], line))
    # assume there can only be 1 digit for each
    for button in line:
        if len(button) == 4:
            if button[0] != 'b':
                # replace
                buttons.append(b_replace(int(button[0]), int(button[-1])))
            else:
                # bksp
                buttons.append(b_backspace())
        elif len(button) == 3:
            # oct
            buttons.append(b_oct())
        elif len(button) == 2:
            if button[0] == '*':
                # mult
                buttons.append(b_mult(int(button[-1])))
            else:
                # div
                buttons.append(b_div(int(button[-1])))
        else:
            buttons.append(b_append(int(button)))

result = set()

@functools.cache
def build_tree(button, val: int) -> int:
    global result
    global buttons
    result.add(val)
    n_val = button(val)
    if n_val in result:
        return n_val
    if n_val == 0:
        return n_val
    elif n_val > 9999:
        return n_val
    else:
        for n_button in buttons:
            build_tree(n_button, n_val)
    return n_val


# sol is a tree
# start from all buttons
# go through all options from that button 
# return once val exceeds 4 digit or would return 0

for button in buttons:
    build_tree(button, 0)
#print(result)
print(sum(result))