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
    top = y == 0 or grid[y-1][x] not in [TB, BR, BL]
    bottom = y+1 < len(grid) and grid[y+1][x] in [BROKEN, TB, TR, TL]
    
    left = x == 0 or grid[y][x-1] not in [LR, TR, BR]
    right = x+1 < len(grid[0]) and grid[y][x+1] in [BROKEN, LR, BL, TL]
    
    if top and bottom and left and right:
        grid[y][x] = BR
        return True
    return False

def check_bl(grid, x, y) -> bool:
    # NOT DONE
    top = y == 0 or grid[y-1][x] not in [TB, BR, BL]
    bottom = y+1 < len(grid) and grid[y+1][x] in [BROKEN, TB, TR, TL]
    
    left = x == 0 or grid[y][x-1] not in [LR, TR, BR]
    right = x+1 < len(grid[0]) and grid[y][x+1] in [BROKEN, LR, BL, TL]
    
    if top and bottom and left and right:
        grid[y][x] = BR
        return True
    return False

def check_tr(grid, x, y) -> bool:
    top = y == 0 or grid[y-1][x] not in [TB, BR, BL]
    bottom = y+1 < len(grid) and grid[y+1][x] in [BROKEN, TB, TR, TL]
    
    left = x == 0 or grid[y][x-1] not in [LR, TR, BR]
    right = x+1 < len(grid[0]) and grid[y][x+1] in [BROKEN, LR, BL, TL]
    
    if top and bottom and left and right:
        grid[y][x] = BR
        return True
    return False

def check_tl(grid, x, y) -> bool:
    top = y == 0 or grid[y-1][x] not in [TB, BR, BL]
    bottom = y+1 < len(grid) and grid[y+1][x] in [BROKEN, TB, TR, TL]
    
    left = x == 0 or grid[y][x-1] not in [LR, TR, BR]
    right = x+1 < len(grid[0]) and grid[y][x+1] in [BROKEN, LR, BL, TL]
    
    if top and bottom and left and right:
        grid[y][x] = BR
        return True
    return False

def check_lr(grid, x, y) -> bool:
    top = y == 0 or grid[y-1][x] not in [TB, BR, BL]
    bottom = y+1 < len(grid) and grid[y+1][x] in [BROKEN, TB, TR, TL]
    
    left = x == 0 or grid[y][x-1] not in [LR, TR, BR]
    right = x+1 < len(grid[0]) and grid[y][x+1] in [BROKEN, LR, BL, TL]
    
    if top and bottom and left and right:
        grid[y][x] = BR
        return True
    return False

def check_tb(grid, x, y) -> bool:
    top = y == 0 or grid[y-1][x] not in [TB, BR, BL]
    bottom = y+1 < len(grid) and grid[y+1][x] in [BROKEN, TB, TR, TL]
    
    left = x == 0 or grid[y][x-1] not in [LR, TR, BR]
    right = x+1 < len(grid[0]) and grid[y][x+1] in [BROKEN, LR, BL, TL]
    
    if top and bottom and left and right:
        grid[y][x] = BR
        return True
    return False   

with open('practice.txt', 'r') as file:
    lines = file.readlines()
    lines = [list(line.strip()) for line in lines]
    
    