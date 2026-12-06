import os

cwd = os.getcwd()

with open(os.path.join(cwd, "inputs",'dag3.txt'), 'r') as f:
    # Read the file and store the values in memory
    treemap = f.read().splitlines()

found_squares = []
treemap_width = len(treemap[0])
treemap_length = len(treemap)

def find_squares_for_position(row, column):
    if row < treemap_length - 1 and column < treemap_width - 1:
        for vertical_shift in range(0, treemap_length - row):
            for horizontal_shift in range(1, treemap_width - column):
                if row + vertical_shift < treemap_length \
                    and column + horizontal_shift < treemap_width \
                    and treemap[row + vertical_shift][column + horizontal_shift] == '#': # Found a potential top-right corner
                    if row + vertical_shift + horizontal_shift < treemap_length \
                        and column + horizontal_shift - vertical_shift >= 0 \
                        and treemap[row + vertical_shift + horizontal_shift][column + horizontal_shift - vertical_shift] == "#":
                        if column - vertical_shift >= 0 \
                            and row + horizontal_shift < treemap_width \
                            and treemap[row + horizontal_shift][column - vertical_shift] == "#":
                            found_squares.append((row, column, horizontal_shift, vertical_shift))

# Find all the squares starting at the top left.
for i, row in enumerate(treemap):
    for j, spot in enumerate(row): # Keep track of position, too
        if spot == '#': # Potential square found
            find_squares_for_position(i, j)

print(len(found_squares))
