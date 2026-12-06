import os

cwd = os.getcwd()

with open(os.path.join(cwd, "inputs",'dag3a.txt'), 'r') as f:
    # Read the file and store the values in memory
    treemap = f.read().splitlines()

found_squares = []
treemap_width = len(treemap[0])
treemap_length = len(treemap)

def find_squares_for_position(row, column):
    if row < treemap_length - 1 and column < treemap_width - 1:
        for potential_top_right in range(column + 1, treemap_width):
            if treemap[row][potential_top_right] == '#': # Found a potential top-right corner
                square_side = potential_top_right - column
                if treemap_length - row  > square_side: # still fits...
                    # Check the other two coordinates
                    if treemap[row + square_side][potential_top_right] == '#':
                        if treemap[row + square_side][column] == '#':
                            found_squares.append((row, column, square_side))

# Find all the squares starting at the top left.
for i, row in enumerate(treemap):
    for j, spot in enumerate(row): # Keep track of position, too
        if spot == '#': # Potential square found
            find_squares_for_position(i, j)

print(len(found_squares))
