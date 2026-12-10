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

def check_br(grid, x, y) -> bool:
    
    if (y+1 < len(grid) and grid[y+1][x] in [TB, TL, TR]) and (x+1 < len(grid[0]) and grid[y][x+1] in [TL, BL, LR]):
        grid[y][x] = BR
        return True
    
    top = y == 0 or grid[y-1][x] not in [TB, BR, BL, BROKEN]
    bottom = y+1 < len(grid) and grid[y+1][x] in [TB, TR, TL, BROKEN]
    
    left = x == 0 or grid[y][x-1] not in [LR, TR, BR, BROKEN]
    right = x+1 < len(grid[0]) and grid[y][x+1] in [LR, BL, TL, BROKEN]
    
    if top and bottom and left and right:
        grid[y][x] = BR
        return True
    
    return False

def check_bl(grid, x, y) -> bool:
    
    if (y+1 < len(grid) and grid[y+1][x] in [TB, TL, TR]) and (x-1 >= 0 and grid[y][x-1] in [TR, BR, LR]):
        grid[y][x] = BL
        return True
    
    top = y == 0 or grid[y-1][x] not in [TB, BR, BL, BROKEN]
    bottom = y+1 < len(grid) and grid[y+1][x] in [TB, TR, TL, BROKEN]
    
    left = x == 0 or grid[y][x-1] in [LR, BR, TR, BROKEN]
    right = (x+1 == len(grid[0])) or grid[y][x+1] not in [LR, TL, BL, BROKEN]
    
    if top and bottom and left and right:
        grid[y][x] = BL
        return True
    return False

def check_tr(grid, x, y) -> bool:
    
    if (y-1 >= 0 and grid[y-1][x] in [TB, BL, BR]) and (x+1 < len(grid[0]) and grid[y][x+1] in [TL, BL, LR]):
        grid[y][x] = TR
        return True
        
    top = y != 0 and grid[y-1][x] in [TB, BR, BL, BROKEN]
    bottom = y+1 == len(grid) or grid[y+1][x] not in [BROKEN, TB, TR, TL]
    
    left = x == 0 or grid[y][x-1] not in [LR, TR, BR, BROKEN]
    right = x+1 < len(grid[0]) and grid[y][x+1] in [BROKEN, LR, BL, TL]
    
    if top and bottom and left and right:
        grid[y][x] = TR
        return True
    return False

def check_tl(grid, x, y) -> bool:
    
    if (y-1 >= 0 and grid[y-1][x] in [TB, BL, BR]) and (x-1 >= 0 and grid[y][x-1] in [TR, BR, LR]):
        grid[y][x] = TL
        return True
    
    top = y != 0 and grid[y-1][x] in [TB, BR, BL, BROKEN]
    bottom = y+1 == len(grid) or grid[y+1][x] not in [TB, TR, TL, BROKEN]
    
    left = x != 0 and grid[y][x-1] in [LR, BR, TR, BROKEN]
    right = (x+1 == len(grid[0])) or grid[y][x+1] not in [LR, TL, BL, BROKEN]

    if top and bottom and left and right:
        grid[y][x] = TL
        return True
    return False

def check_lr(grid, x, y) -> bool:
    
    top = y == 0 or grid[y-1][x] not in [TB, BR, BL]
    bottom = y+1 == len(grid) or grid[y+1][x] not in [TB, TR, TL]
    
    left = x != 0 and grid[y][x-1] in [LR, TR, BR]
    right = x+1 < len(grid[0]) and grid[y][x+1] in [LR, BL, TL]
    
    if top and bottom and left and right:
        grid[y][x] = LR
        return True
    return False

def check_tb(grid, x, y) -> bool:
    top = y != 0 and grid[y-1][x] in [TB, BR, BL]
    bottom = y+1 < len(grid) and grid[y+1][x] in [TB, TR, TL]
    
    left = x == 0 or grid[y][x-1] not in [LR, TR, BR]
    right = (x+1 == len(grid[0])) or grid[y][x+1] not in [LR, TL, BL]
    
    if top and bottom and left and right:
        grid[y][x] = TB
        return True
    return False   

TILES = [check_br, check_bl, check_tr, check_tl, check_lr, check_tb]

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
    
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            co = cost(c, x, y)
            total_time += co

print(total_time)