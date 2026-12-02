order = "roygbv"
order_pos = 0

dist = 0

dist_map: dict = {'r': 6, 'o': 1, "y":2, 'g':3, 'b':4, 'v':5}
dist_map_i = {v: k for k, v in dist_map.items()}

with open('input.txt', 'r') as file:
    lines = file.readlines()
    program = lines[0]
    
    n_program = [dist_map[c] for c in program]
    n_program.sort(reverse = True)
    program = [dist_map_i[n] for n in n_program]
    
    program = ''.join(program)
    for c in program:
        if c == order[order_pos]:
            dist += 6
            continue
        while c != order[order_pos]:
            order_pos += 1
            dist += 1
            order_pos = order_pos % len(order)

print(dist)
