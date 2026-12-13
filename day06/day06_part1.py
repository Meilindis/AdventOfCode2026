import os
from collections import defaultdict

cwd = os.getcwd()

graph = defaultdict(set)

def add_edge(origin_node, nodes):
    for destination_node in nodes:
        graph[origin_node].add(int(destination_node))
        graph[int(destination_node)].add(origin_node)

# Read the file and store the values in memory        
with open(os.path.join(cwd, "inputs",'dag6ex.txt'), 'r') as f:
    manual = f.read().splitlines()

for line in manual:
    # Parse line: extract all from-tos and add to list of lists
    temp = line.split('-')
    destinations = temp[1].split(',')
    add_edge(int(temp[0]), destinations)

print(graph)

# Corners have only 2 incoming edges. Find the 4 corners.
# Find the node that has an equal shortest distance to every corner node.
