squares: int = 0

with open('input.txt', 'r') as file:
    lines = file.readlines()
    
    
    for y, line in enumerate(lines):
        line = line.strip()
        for x, c in enumerate(line):
            if c == "#":
                # find squares
                dist_x = len(line) - (x)
                dist_y = len(lines) - (y)
                dist = min(dist_x, dist_y)
                for i in range(1, dist):
                    tr = lines[y][x+i] == '#'
                    bl = lines[y+i][x] == '#'
                    br = lines[y+i][x+i] == '#'
                    if tr and bl and br:
                        squares += 1
                        
print(squares)
