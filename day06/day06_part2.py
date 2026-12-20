import os
import math
from collections import defaultdict, deque
import numpy as np

cwd = os.getcwd()

graph = defaultdict(list)

def add_edge(origin_node, nodes):
    for destination_node in nodes:
        graph[origin_node].append(int(destination_node))
        graph[int(destination_node)].append(origin_node)

def remove_edge(node1, node2):
    if node2 in graph[node1]:
        graph[node1].remove(node2)
    if node1 in graph[node2]:
        graph[node2].remove(node1)

def find_common_neighbour(node1, node2):
    neighbours1 = graph[node1]
    neighbours2 = graph[node2]
    common_neighbours = list(set(neighbours1).intersection(neighbours2))
    if len(common_neighbours) == 1:
        return int(common_neighbours[0])
    else:
        return None

# Read the file and store the values in memory        
with open(os.path.join(cwd, "inputs",'dag6ex.txt'), 'r') as f:
    manual = f.read().splitlines()

for line in manual:
    # Parse line: extract all from-tos and add to list of lists
    from_to = line.split('-')
    destinations = from_to[1].split(',')
    add_edge(int(from_to[0]), destinations)

# The field is a square, so one side has sqrt(total) nodes and that number minus one edges.
side_length = int(math.sqrt(len(graph)))
# Since you cannot move diagonally, the distance from a corner to the centre is 2 x 0.5 x side_length.

# Corners have only 2 incoming edges. Find the 4 corners.
corners = []
for item in graph:
    if len(graph[item]) == 2:
        corners.append(item)

# Build a grid from the nodes.
# Start with a corner and add it to a 2D array at [0][0]. 
# Add one of the edges to [0][1].
# The other corner's edge goes to [1][0]. 
# Then find [1][1] by comparing the connections from [1][0] and [0][1]. 
# Their common node is added to [1][1].
# Then you can add [0][2] and [2][0] (only one node remaining for each). 
# Repeat until the array is filled.

# 7--8--3
# |  |  | 
# 5--6--1
# |  |  |
# 2--9--4

def fill_grid(origin, right):
    grid[0][0] = origin
    grid[0][1] = right # to the right of origin
    for row in range(0, side_length - 1):
        for column in range(0, side_length - 1):
            remove_edge(origin, right)
            # Find down
            if grid[row + 1][column] == 0:
                grid[row + 1][column] = graph[origin][0]
                remove_edge(origin, grid[row + 1][column])
            # Find down-right
            grid[row + 1][column + 1] = find_common_neighbour(int(grid[row + 1][column]), right)
            remove_edge(grid[row + 1][column], grid[row + 1][column + 1])
            remove_edge(grid[row][column + 1], grid[row + 1][column + 1])
            if column == side_length - 2: 
                origin = int(grid[row + 1][0])
                right = int(grid[row + 1][column + 1])
            else:
                origin = int(grid[row + 1][column])
                right = graph[origin][0]
                grid[row][column + 2] = right

grid = np.zeros([side_length, side_length], dtype=int)

# Set up first 2 nodes and remove connections so that they aren't used anymore
origin = corners[0]
down = graph[corners[0]][0]
remove_edge(origin, down)

fill_grid(origin, down)

print(grid)