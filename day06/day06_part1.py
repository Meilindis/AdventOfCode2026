import os
import math
from collections import defaultdict, deque

cwd = os.getcwd()

graph = defaultdict(set)

def add_edge(origin_node, nodes):
    for destination_node in nodes:
        graph[origin_node].add(int(destination_node))
        graph[int(destination_node)].add(origin_node)

# Read the file and store the values in memory        
with open(os.path.join(cwd, "inputs",'dag6.txt'), 'r') as f:
    manual = f.read().splitlines()

for line in manual:
    # Parse line: extract all from-tos and add to list of lists
    from_to = line.split('-')
    destinations = from_to[1].split(',')
    add_edge(int(from_to[0]), destinations)

# The field is a square, so one side has sqrt(total) nodes and that number minus one edges.
side_length = int(math.sqrt(len(graph)) - 1)
# Since you cannot move diagonally, the distance from a corner to the centre is 2 x 0.5 x side_length.

# Look for the minimum distance from origin to destination, breadth-first
def find_minimum_distance(origin, destination):
    visited = {}  # Dict to keep track of visited nodes
    queue = deque([origin])  # Initialize the queue with the starting node
    distances = {origin: 0} # Keep track of the distance of each node to the origin node

    while queue:  
        node = queue.popleft()  

        if node == destination and distances[node] == side_length: # Found a match
            return 1  # Stop processing and return success

        # Enqueue all unvisited neighbors (children) of the current node
        for neighbour in graph[node]:
            if neighbour not in distances: # Add distances from new nodes to origin 
                distances[neighbour] = distances[node] + 1
            if neighbour not in visited: # Mark new nodes as visited
                visited[neighbour] = node
                queue.append(neighbour)  
    return 0 # Nothing found, return failure

# Corners have only 2 incoming edges. Find the 4 corners.
corners = []
# Centre nodes will have 4 edges, so only look at those.
centre_nodes = []
for item in graph:
    if len(graph[item]) == 2:
        corners.append(item)
    elif len(graph[item]) == 4:
        centre_nodes.append(item)

# Find the node that has an equal shortest distance to every corner node.
if len(corners) == 4: # Need to have 4 corners
    # For each potential centre point, calculate the minimum distance to 3 corners.
    # If those are the same, we've found the centre node.
    for node in centre_nodes:
        matchfound = 0
        for corner in corners:
            print("Checking from corner " + str(corner) + " to node " + str(node) )
            visited = [corner]
            matchfound += find_minimum_distance(corner, node)
            if matchfound == 0:
                break # if no match for one corner, the rest isn't necessary
            if matchfound == 4: # All four corners are at the minimum distance
                print("Match found! Centre node: " + str(node))
                break
        if matchfound == 4:
            break
