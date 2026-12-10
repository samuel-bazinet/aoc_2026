from dataclasses import dataclass
import sys

# Increase the limit (ye it's that much)
sys.setrecursionlimit(10000)


@dataclass
class Coord:
    x: int
    y: int

total_time = 0

OBS = '#'
BR = 'F'
BL = '7'
TR = 'L'
TL = 'J'
LR = '-'
TB = '|'
BROKEN = '.'

COSTS = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    '.': 0,
    '#': 0
}

def cost(char: str, x: int, y: int) -> int:
    return COSTS[char]*(1+(1000*x)+y)

def fill_tile(grid: list[list[str]], x: int, y: int) -> bool:
    top = y != 0 and grid[y-1][x] in [BR, BL, TB, BROKEN]
    top_s = y != 0 and grid[y-1][x] in [BR, BL, TB]
    bottom = y+1 < len(grid) and grid[y+1][x] in [TL, TR, TB, BROKEN]
    bottom_s = y+1 < len(grid) and grid[y+1][x] in [TL, TR, TB]
    left = x != 0 and grid[y][x-1] in [BR, TR, LR, BROKEN]
    left_s = x != 0 and grid[y][x-1] in [BR, TR, LR]
    right = x+1 < len(grid[0]) and grid[y][x+1] in [BL, TL, LR, BROKEN]
    right_s = x+1 < len(grid[0]) and grid[y][x+1] in [BL, TL, LR]
    
    if int(top) + int(bottom) + int(left) + int(right) == 2:
        # Trivial cases
        if top and bottom:
            grid[y][x] = TB
            return True
        elif top and left:
            grid[y][x] = TL
            return True
        elif top and right:
            grid[y][x] = TR
            return True
        elif bottom and left:
            grid[y][x] = BL
            return True
        elif bottom and right:
            grid[y][x] = BR
            return True
        elif left and right:
            grid[y][x] = LR
            return True
    elif int(top_s) + int(bottom_s) + int(left_s) + int(right_s) == 2:
        if top_s and bottom_s:
            grid[y][x] = TB
            return True
        elif top_s and left_s:
            grid[y][x] = TL
            return True
        elif top_s and right_s:
            grid[y][x] = TR
            return True
        elif bottom_s and left_s:
            grid[y][x] = BL
            return True
        elif bottom_s and right_s:
            grid[y][x] = BR
            return True
        elif left_s and right_s:
            grid[y][x] = LR
            return True
    else:
        return False
    
def backtrack(grid: list[list[str]], coords: list[Coord]) -> bool:
    if len(coords) == 0:
        return verify_grid(grid)
    x, y = coords[0].x, coords[0].y
    
    top = y != 0 and grid[y-1][x] in [BR, BL, TB, BROKEN]
    top_s = y != 0 and grid[y-1][x] in [BR, BL, TB]
    bottom = y+1 < len(grid) and grid[y+1][x] in [TL, TR, TB, BROKEN]
    bottom_s = y+1 < len(grid) and grid[y+1][x] in [TL, TR, TB]
    left = x != 0 and grid[y][x-1] in [BR, TR, LR, BROKEN]
    left_s = x != 0 and grid[y][x-1] in [BR, TR, LR]
    right = x+1 < len(grid[0]) and grid[y][x+1] in [BL, TL, LR, BROKEN]
    right_s = x+1 < len(grid[0]) and grid[y][x+1] in [BL, TL, LR]
    
    if int(top) + int(bottom) + int(left) + int(right) <= 1:
        return False
    
    possible = []
    
    if top_s and left_s:
        grid[y][x] = TL
        # pruning
        if verify_grid(grid, (x, y)):
            if backtrack(grid, coords[1:]):
                return True
            else:
                grid[y][x] = BROKEN
                return False
        else:
            grid[y][x] = BROKEN
            return False
    elif top_s and right_s:
        grid[y][x] = TR
        if verify_grid(grid, (x, y)):
            if backtrack(grid, coords[1:]):
                return True
            else:
                grid[y][x] = BROKEN
                return False
        else:
            grid[y][x] = BROKEN
            return False
    elif bottom_s and left_s:
        grid[y][x] = BL
        if verify_grid(grid, (x, y)):
            if backtrack(grid, coords[1:]):
                return True
            else:
                grid[y][x] = BROKEN
                return False
        else:
            grid[y][x] = BROKEN
            return False
    elif bottom_s and right_s:
        grid[y][x] = BR
        if verify_grid(grid, (x, y)):
            if backtrack(grid, coords[1:]):
                return True
            else:
                grid[y][x] = BROKEN
                return False
        else:
            grid[y][x] = BROKEN
            return False
    elif left_s and right_s:
        grid[y][x] = LR
        if verify_grid(grid, (x, y)):
            if backtrack(grid, coords[1:]):
                return True
            else:
                grid[y][x] = BROKEN
                return False
        else:
            grid[y][x] = BROKEN
            return False
    elif top_s and bottom_s:
        grid[y][x] = TB
        if verify_grid(grid, (x, y)):
            if backtrack(grid, coords[1:]):
                return True
            else:
                grid[y][x] = BROKEN
                return False
        else:
            grid[y][x] = BROKEN
            return False
    
    if top_s:
        if bottom:
            possible += TB
        if left:
            possible += TL
        if right:
            possible += TR
    elif bottom_s:
        if top:
            possible += TB
        if left:
            possible += BL
        if right:
            possible += BR
    elif left_s:
        if top:
            possible += TL
        if bottom:
            possible += BL
        if right:
            possible += LR
    elif right_s:
        if top:
            possible += TR
        if bottom:
            possible += BR
        if left:
            possible += LR
    else:
        if top and bottom:
            possible += TB
        if top and left:
            possible += TL
        if top and right:
            possible += TR
        if bottom and left:
            possible += BL
        if bottom and right:
            possible += BR
        if left and right:
            possible += LR
            
    for op in possible:
        grid[y][x] = op
        if backtrack(grid, coords[1:]):
            return True
    grid[y][x] = BROKEN
    return False
        
def verify_grid(grid: list[list[str]], start = (0, 0)) -> bool:
    global bad_count
    x = start[0]
    y = start[1]
    visited = set()
    size = len(grid)*len(grid[0]) - bad_count
    while len(visited) < size:
        cur = grid[y][x]
        if cur == '.':
            return True
        visited.add((x, y))
        if cur == TB:
            if (x, y-1) in visited:
                if (x, y+1) in visited:
                    # done
                    break
                else:
                    y = y+1
            else:
                y = y-1
        if cur == TL:
            if (x, y-1) in visited:
                if (x-1, y) in visited:
                    # done
                    break
                else:
                    x=x-1
            else:
                y = y-1
        if cur == TR:
            if (x, y-1) in visited:
                if (x+1, y) in visited:
                    # done
                    break
                else:
                    x = x+1
            else:
                y = y-1
        if cur == BR:
            if (x+1, y) in visited:
                if (x, y+1) in visited:
                    # done
                    break
                else:
                    y = y+1
            else:
                x = x+1
        if cur == BL:
            if (x, y+1) in visited:
                if (x-1, y) in visited:
                    # done
                    break
                else:
                    x = x-1
            else:
                y = y+1
        if cur == LR:
            if (x+1, y) in visited:
                if (x-1, y) in visited:
                    # done
                    break
                else:
                    x = x-1
            else:
                x = x+1
    # print(len(visited), size)
    return len(visited) == size
                    
bad_count = 0

with open('input.txt', 'r') as file:
    lines = file.readlines()
    lines = [list(line.strip()) for line in lines]
    modified = True
    while modified:
        modified = False
        for y, line in enumerate(lines):
            for x, c in enumerate(line):
                if c == '.':
                    if fill_tile(lines, x, y):
                        modified = True
                        
    empty = []  
    # determine coord left to do
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            if c == '.':
                empty.append(Coord(x, y))
            elif c == '#':
                bad_count += 1
    # for line in lines:
    #     print(''.join(line))
                
    backtrack(lines, empty)
    # print()
    # for line in lines:
    #     print(''.join(line))
    
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            co = cost(c, x, y)
            total_time += co

print(total_time)