import os

cwd = os.getcwd()

# Set up dictionary with distances between colours
rainbow = dict.fromkeys(['ro', 'oy', 'yg', 'gb', 'bv', 'vr'], 1)
rainbow.update(dict.fromkeys(['ry', 'og', 'yb', 'gv', 'br', 'vo'], 2))
rainbow.update(dict.fromkeys(['rg', 'ob', 'yv', 'gr', 'bo', 'vy'], 3))
rainbow.update(dict.fromkeys(['rb', 'ov', 'yr', 'go', 'by', 'vg'], 4))
rainbow.update(dict.fromkeys(['rv', 'or', 'yo', 'gy', 'bg', 'vb'], 5))
rainbow.update(dict.fromkeys(['rr', 'oo', 'yy', 'gg', 'bb', 'vv'], 6))

# Open program file and load into memory 
with open(os.path.join(cwd, "inputs",'dag2a.txt'), 'r') as f:
    program = f.read().strip('\n')

# Set up the initial values
origin = 'r'
distance = 0

# Iterate through the program and tally the distances
for target in program:
    distance += rainbow[origin + target]
    origin = target

# Print the total distance
print(distance)