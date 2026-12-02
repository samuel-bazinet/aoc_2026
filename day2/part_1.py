order = "roygbv"
order_pos = 0

dist = 0

with open('input.txt', 'r') as file:
    lines = file.readlines()
    program = lines[0]
    
    for c in program:
        if c == order[order_pos]:
            dist += 6
            continue
        while c != order[order_pos]:
            order_pos += 1
            dist += 1
            order_pos = order_pos % len(order)

print(dist)
