squares: int = 0

with open('input.txt', 'r') as file:
    lines = file.readlines()
    
    for y, line in enumerate(lines):
        line = line.strip()
        if y == 0:
            continue
        for x, c in enumerate(line):
            if x == 0:
                continue
            # assume is "top right of inner square"
            # increase radius until closest edge is reached
            dist = min(len(lines)-y, len(line)-x)+1
            for r in range(1, dist):
                for offset in range(r):
                    # roll top left corner until they reach top right
                    tl = lines[y-1][x-1+offset] == "#"
                    tr = lines[y-1+offset][x-1+r] == "#"
                    bl = lines[y-1+r-offset][x-1] == "#"
                    br = lines[y-1+r][x-1+r-offset] == "#"
                    if tl and tr and bl and br:
                        squares += 1
                        
print(squares)
