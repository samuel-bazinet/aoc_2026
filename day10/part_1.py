from dataclasses import dataclass

directions = [(0,1), (1, 0), (0, -1), (-1, 0)]

grids: list[list[list[str]]] = []

@dataclass(frozen=True)
class Coord:
    x: int
    y: int
    
def get_neighbour(g: list[list[str]], source: Coord) -> list[Coord]:
    neigh = []
    for dir in directions:
        if g[source.y+dir[1]][source.x + dir[0]] != '#':
            neigh.append(Coord(source.x + dir[0], source.y+dir[1]))
    return neigh

def bfs(g: list[list[str]], source: Coord) -> dict[Coord, int]:
    dist = {source: 0}
    dist[source] = 0
    queue = [source]
    prev = {source: None}
    visited: set = set()
    while len(queue) > 0:
        node = queue.pop(0)
        visited.add(node)
        
        for neighbor in get_neighbour(g, node):
            if neighbor not in visited:
                dist[neighbor] = dist[node] + 1
                prev[neighbor] = node
                queue.append(neighbor)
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
        for robot in robots:
            paths = bfs(grid, robot)
            near_shelters = []
            for shel in shelters:
                if shel in paths:
                    near_shelters.append(shel)
            min_dist = 100000
            best_shel = Coord(0, 0)
            for shel in near_shelters:
                if paths[shel] < min_dist:
                    min_dist = paths[shel]
                    best_shel = shel
            grid_dist += min_dist
        total *= grid_dist
    print(total)