from dataclasses import dataclass
import heapq

directions = [(0,1), (1, 0), (0, -1), (-1, 0)]

grids: list[list[list[str]]] = []

@dataclass(frozen=True)
class Coord:
    x: int
    y: int
    
def get_end_pos(g: list[list[str]], source: Coord, dir: tuple[int, int]) -> Coord:
    if g[source.y+dir[1]][source.x+dir[0]] != "#":
        return Coord(source.x+dir[0], source.y+dir[1])
    return source

def make_key(comp: list[Coord]) -> str:
    
    return ' '.join([f'{a.x},{a.y}' for a in comp]) 

def make_source(key: str) -> list[Coord]:
    sources = []
    keys = key.split(' ')
    for key in keys:
        key = key.split(',')
        sources.append(Coord(int(key[0]), int(key[1])))
    return sources

def bfs(g: list[list[str]], source: list[Coord], target: list[Coord]) -> dict[Coord, int]:
    target = make_key(target)
    source = make_key(source)
    dist = {source: 0}
    dist[source] = 0
    queue = [(0, source)]
    while len(queue) > 0:
        dis, node = heapq.heappop(queue)
        
        for dir in directions:
            node_c = make_source(node)
            next = []
            for r in node_c:
                next.append(get_end_pos(g, r, dir))
            neighbor = make_key(next)
            n_dist = dis + 1
            if neighbor not in dist or n_dist < dist[neighbor]:
                dist[neighbor] = n_dist
                heapq.heappush(queue, (n_dist, neighbor))
            if neighbor == target:
                return dist
    return dist

total = 1

with open('input.txt', 'r') as file:
    lines = file.readlines()
    grid = []
    for line in lines:
        line = line.strip()
        if len(line) <= 1:
            grids.append(grid)
            grid = []
        else:
            grid.append(list(line))
    grids.append(grid)
    
    for grid in grids:
        # print(grid)
        robots: list[Coord] = []
        shelters: list[Coord] = []
        grid_dist = 0
        # find all robots and shelters
        for y, line in enumerate(grid):
            for x, c in enumerate(line):
                if c == '@':
                    robots.append(Coord(x, y))
                elif c == 'S':
                    shelters.append(Coord(x, y))
        # find all paths from all robots
        paths = bfs(grid, robots, shelters)
        grid_dist += paths[make_key(shelters)]
        print(grid_dist)
        total *= grid_dist
    print(total) # totally did not take 20 min to run :)