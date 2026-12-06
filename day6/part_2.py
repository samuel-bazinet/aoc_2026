import heapq
import networkx as nx
import matplotlib.pyplot as plt

def dijkstra_target(g: dict[str, list[str]], source: str, target: str) -> int:
    dist = {node: len(g) for node in g.keys()}
    dist[source] = 0
    queue = [(0, source)]
    prev = {node: None for node in g}
    while len(queue) > 0:
        dis, node = heapq.heappop(queue)
        
        if dis > dist[node]:
            continue
        
        for neighbor in g[node]:
            n_dist = dis + 1
            
            if n_dist < dist[neighbor]:
                dist[neighbor] = n_dist
                prev[neighbor] = node
                heapq.heappush(queue, (n_dist, neighbor))
    
    return dist[target]

connections: dict[str, list[str]] = {}
pairs = []

with open('input.txt', 'r') as file:
    lines = file.readlines()
    for line in lines:
        line = line.strip().split('-')
        l_id = line[0]
        conns = line[1].split(',')
        for con in conns:
            pairs.append((l_id, con))
            if l_id in connections:
                connections[l_id].append(con)
            else:
                connections[l_id] = [con]
            if con in connections:
                connections[con].append(l_id)
            else:
                connections[con] = [l_id]

G = nx.Graph()
for (a, b) in pairs:
    G.add_edge(a, b)

color_map = ['red' if node == '2026' or node == '1' or node == '2' or node == '3' else 'skyblue' for node in G.nodes()]

pos = nx.nx_agraph.graphviz_layout(G,prog='neato', args ='')
plt.figure(figsize=(32,18))
nx.draw_networkx(G, pos,font_size=12, node_color=color_map)
labels = nx.get_edge_attributes(G,'weight')
nx.draw_networkx_edge_labels(G,pos,edge_labels=labels,label_pos=0.5, font_size=12)
plt.margins(0.1,0.1)
plt.show()

# There's probably something there but I should graph it for time
# # find 1, 2, 3
# # start goign through their neighbours until 2026 is found

# poss = {1: (47, 30), 2: (29, 59), 3:(56, 35)}
# # poss = {1: (11, 20), 2: (10, 22), 3:(12, 20)}
# # (x, y)

# # target = '7'
# target = '2026'

# # determine path length between 1,2, and 3 and target (7 or 2026)
# #   should run dkistra from all 3
# d1 = dijkstra_target(connections, '1', target)
# d2 = dijkstra_target(connections, '2', target)
# d3 = dijkstra_target(connections, '3', target)

# # print(d1, d2, d3)
# # should get 3 values, should be able to solve from there
# # manhathan 45 degree thing?

# uv_points = []
# distances = [d1, d2, d3]
# print(distances)

# uv_points.append((poss[1][0] + poss[1][1], poss[1][0] - poss[1][1])) 
# uv_points.append((poss[2][0] + poss[2][1], poss[2][0] - poss[2][1])) 
# uv_points.append((poss[3][0] + poss[3][1], poss[3][0] - poss[3][1])) 

# u_min = max(u - d for (u, _), d in zip(uv_points, distances))
# u_max = min(u + d for (u, _), d in zip(uv_points, distances))
# v_min = max(v - d for (_, v), d in zip(uv_points, distances))
# v_max = min(v + d for (_, v), d in zip(uv_points, distances))

# # print(u_min, u_max)
# # print(v_min, v_max)

# u_can = {u_min, u_max}
# v_can = {v_min, v_max}
    
# for u_i, v_i in uv_points:
#     if u_min <= u_i <= u_max:
#         u_can.add(u_i)
#     if v_min <= v_i <= v_max:
#         v_can.add(v_i)
    
# pos_sol = []

# for u in u_can:
#     for v in v_can:
#         if all(max(abs(u-u_i), abs(v-v_i)) == d for (u_i, v_i), d in zip(uv_points, distances)):
#             if (u+v)%2 == 0:
#                 x = (u+v)/2
#                 y = (u-v)/2
#                 pos_sol.append((int(x), int(y)))

# # this gives too many sols :(
# print(pos_sol)