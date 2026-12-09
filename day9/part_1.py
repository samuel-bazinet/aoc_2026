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

def find_tile(grid: list[list[str]], x: int, y: int) -> bool:
    top = y != 0 and grid[y-1] in [BR, BL, TB, BROKEN]
    bottom = y+1 < len(grid) and grid[y+1] in [TL, TR, TB, BROKEN]
    left = x != 0 and grid[x-1] in [BR, TR, LR, BROKEN]
    right = x+1 < len(grid[0]) and grid[x+1] in [BL, TL, LR, BROKEN]
    
    if int(top) + int(bottom) + int(left) + int(right) == 2:
        pass
        # check every pair
    else:
        return False

with open('practice.txt', 'r') as file:
    lines = file.readlines()
    lines = [list(line.strip()) for line in lines]
    modified = True
    while modified:
        modified = False
        for y, line in enumerate(lines):
            for x, c in enumerate(line):
                if c == '.':
                    for tile in TILES:
                        if tile(lines, x, y):
                            modified = True
                            break

    
    for line in lines:
        print(''.join(line))
    
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            co = cost(c, x, y)
            total_time += co

print(total_time)