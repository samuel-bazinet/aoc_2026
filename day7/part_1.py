
positions = {}

SHOVEL = "SHOVEL"

def pos(x:int, y:int):
    def inner():
        return (x, y)
    return inner

def fro(x:int, y:int, base:str):
    def inner():
        global positions
        b_pos = positions[base]()
        return (x+b_pos[0], y+b_pos[1])
    return inner
    
def between(a:str, b:str):
    def inner():
        global positions
        a_pos = positions[a]()
        b_pos = positions[b]()
        return ((a_pos[0]+b_pos[0])//2, (a_pos[1]+b_pos[1])//2)
    return inner

with open('input.txt', 'r') as file:
    lines = file.readlines()
    for line in lines:
        line = line.strip().split(' ')
        if 'at' in line:
            position = line[-1].split(',')
            positions[line[0]] = pos(int(position[0]), int(position[1]))
        elif 'between' in line:
            a = line[-3]
            b = line[-1]
            positions[line[0]] = between(a, b)
        else:
            diff = line[2].split(',')
            positions[line[0]] = fro(int(diff[0]), int(diff[1]), line[-1])
            

print(positions[SHOVEL]())            
# basically go backwards
