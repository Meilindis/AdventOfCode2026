import os
import math
from collections import defaultdict, deque
import numpy as np
import copy

cwd = os.getcwd()

graph = defaultdict(list)

# Add a connection between two nodes (both directions)
def add_edge(origin_node, nodes):
    for destination_node in nodes:
        graph[origin_node].append(int(destination_node))
        graph[int(destination_node)].append(origin_node)

# Remove a connection between two nodes (both directions)
def remove_edge(node1, node2, connections_graph):
    if node2 in connections_graph[node1]:
        connections_graph[node1].remove(node2)
    if node1 in connections_graph[node2]:
        connections_graph[node2].remove(node1)

# Find the first node that is a neighbour of two given nodes
def find_common_neighbour(node1, node2, connections_graph):
    neighbours1 = connections_graph[node1]
    neighbours2 = connections_graph[node2]
    common_neighbours = list(set(neighbours1).intersection(neighbours2))
    if len(common_neighbours) == 1:
        return int(common_neighbours[0])
    else:
        return None

# Fill a 2D array with nodes according to their defined connections
def fill_grid(origin, right, grid, connections_graph):
    grid[0][0] = origin
    grid[0][1] = right # to the right of origin
    for row in range(0, side_length - 1):
        for column in range(0, side_length - 1):
            remove_edge(origin, right, connections_graph)
            # Find down
            if grid[row + 1][column] == 0:
                grid[row + 1][column] = connections_graph[origin][0]
                remove_edge(origin, grid[row + 1][column], connections_graph)
            # Find down-right
            grid[row + 1][column + 1] = find_common_neighbour(int(grid[row + 1][column]), right, connections_graph)
            remove_edge(grid[row + 1][column], grid[row + 1][column + 1], connections_graph)
            remove_edge(grid[row][column + 1], grid[row + 1][column + 1], connections_graph)
            if column == side_length - 2: # Don't step further to the right, go to next row
                origin = int(grid[row + 1][0])
                right = int(grid[row + 1][1])
            else: # Step one to the right
                origin = int(grid[row][column + 1])
                if grid[row][column + 2] == 0:
                    right = connections_graph[origin][0]
                else:
                    right = int(grid[row][column + 2])
                grid[row][column + 2] = right

# Rotate a grid 90 degrees clockwise
def rotate_grid(mygrid):
    return [[mygrid[j][i] for j in range(len(mygrid))] for i in range(len(mygrid[0]) - 1, -1, -1)]

# Add a given delta to a coordinate to move it to a different spot
def add_delta(coord, delta):
    return (coord[0] + delta[0], coord[1] + delta[1])

# ---------------------------------------------------------------------------------------------------

# Read the file and store the values in memory        
with open(os.path.join(cwd, "inputs",'dag6.txt'), 'r') as f:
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

# Coordinates as found in the generated grid
coord1 = ()
coord2 = ()
coord3 = ()
coord2026 = ()

# Target coordinates, to be reached by rotating/flipping the grid and adding a delta
targetcoord1 = (47,30)
targetcoord2 = (29,59)
targetcoord3 = (56,35)
targetcoord2026 = () # to be determined

# -----------------------------------------------------------------------------------

for orientation in range(0, 2): # (as-is, and flipped)
    # Copy the graph because we empty it during filling the grid
    connections_graph = copy.deepcopy(graph)
    # A grid to store the nodes
    grid = np.zeros([side_length, side_length], dtype=int)
    # Set up first 2 nodes and remove connections so that they aren't used anymore
    origin = corners[0]
    right = connections_graph[corners[0]][orientation] # (choosing the other connection flips the grid)
    remove_edge(origin, right, connections_graph)

    # Fill the grid based on the first two defined corners
    fill_grid(origin, right, grid, connections_graph)

    # Rotate at most 4 times to get all cases
    for timesrotated in range(0, 4):
        rotate90 = rotate_grid(grid)

        for row in range(0, side_length):
            for column in range(0, side_length):
                if rotate90[row][column] == 1:
                    coord1 = (row, column)
                elif rotate90[row][column] == 2:
                    coord2 = (row, column)
                elif rotate90[row][column] == 3:
                    coord3 = (row, column)
                elif rotate90[row][column] == 2026:
                    coord2026 = (row, column)

        deltacoord = (targetcoord1[0] - coord1[0], targetcoord1[1] - coord1[1])

        if add_delta(coord2, deltacoord) == targetcoord2 and add_delta(coord3, deltacoord) == targetcoord3:
            print("The answer is " + str(add_delta(coord2026, deltacoord)))
            break
    break
