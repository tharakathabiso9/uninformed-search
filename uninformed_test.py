import networkx as nx
import matplotlib.pyplot as plt

from bfs import bfs
from dfs import dfs
from iddfs import iddfs

# Your graph
graph = {
#add your (code) graph here as a dictionary

'A': ['B','C'],
'B': ['D','E'],
'E':['G'],
'D':[],
'C':['F'],
'F':[],
'G':[]



}

# Create directed graph
G = nx.DiGraph()

# Add edges
for node, neighbors in graph.items():
    for neighbor in neighbors:
        G.add_edge(node, neighbor)

# Draw
plt.figure(figsize=(6, 5))
pos = nx.spring_layout(G)  # auto layout

nx.draw(
    G, pos,
    with_labels=True,
    node_color='lightblue',
    node_size=2000,
    font_size=12,
    font_weight='bold',
    arrows=True
)

plt.title("Graph Representation")
plt.show()

start = 'A'

print("BFS:",bfs(graph,start)) #add function calls with their respective arguments
print("DFS:",dfs(graph,start)) #add function calls with their respective arguments
print("IDDFS:",iddfs(graph,start,3)) #add function calls with their respective arguments