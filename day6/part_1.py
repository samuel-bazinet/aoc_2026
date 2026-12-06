
connections: dict[str, list[str]] = {}
with open('input.txt', 'r') as file:
    lines = file.readlines()
    for line in lines:
        line = line.strip().split('-')
        l_id = line[0]
        conns = line[1].split(',')
        for con in conns:
            if l_id in connections:
                connections[l_id].append(con)
            else:
                connections[l_id] = [con]
            if con in connections:
                connections[con].append(l_id)
            else:
                connections[con] = [l_id]

# corners will have 2 con
# out edge will have 3
# inner will have 4

# sort into out and in
# remove out
removed = set()

while len(connections) > 1:
    print(len(connections))
    out = set()
    for l, con in connections.items():
        r = None
        for c in con:
            if c in removed:
                out.add(l)
        
        if len(con) < 4:
            out.add(l)
            
    for l in out:
        connections.pop(l)
        removed.add(l)

print(connections)
