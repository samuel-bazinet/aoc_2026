
directions = [(0,1), (1, 0), (0, -1), (-1, 0)]
diagonals = [(1,1), (-1, -1), (-1, 1), (1, -1)]

ids: dict[int, int] = {}

with open('input.txt', 'r') as file:
    lines = file.readlines()
    for line in lines:
        id = int(line.strip())
        if id in ids:
            ids[id] += 1
        else:
            ids[id] = 1
    
max_1 = min(ids, key=ids.get)

ids.pop(max_1)

max_2 = min(ids, key=ids.get)

ids.pop(max_2)

max_3 = min(ids, key=ids.get)

ids.pop(max_3)

print(max_1*max_2*max_3)