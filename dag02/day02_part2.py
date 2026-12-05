# Rearrange the program to go longest distance to shortest distance.

import os

cwd = os.getcwd()

# Set up list of furthest distance from red etc
convert_to_numbers = {'r': 0, 'v': 1, 'b': 2, 'g': 3, 'y': 4, 'o': 5}
convert_to_characters = {0: 'r', 1: 'v', 2: 'b', 3: 'g', 4: 'y', 5: 'o'}

# Set up dictionary with distances between colours
rainbow = dict.fromkeys(['ro', 'oy', 'yg', 'gb', 'bv', 'vr'], 1)
rainbow.update(dict.fromkeys(['ry', 'og', 'yb', 'gv', 'br', 'vo'], 2))
rainbow.update(dict.fromkeys(['rg', 'ob', 'yv', 'gr', 'bo', 'vy'], 3))
rainbow.update(dict.fromkeys(['rb', 'ov', 'yr', 'go', 'by', 'vg'], 4))
rainbow.update(dict.fromkeys(['rv', 'or', 'yo', 'gy', 'bg', 'vb'], 5))
rainbow.update(dict.fromkeys(['rr', 'oo', 'yy', 'gg', 'bb', 'vv'], 6))

# Open program file and load into memory 
with open(os.path.join(cwd, "inputs",'dag2b.txt'), 'r') as f:
    program = f.read().strip('\n')

# Convert program to numerical values
converted_to_numbers = []
optimised_program = []

for character in program:
    converted_to_numbers.append(convert_to_numbers[character])

# Sort the resulting list of numbers
converted_to_numbers.sort()

# Convert back to program
for number in converted_to_numbers:
    optimised_program.append(convert_to_characters[number])

# Set up the initial values
origin = 'r'
distance = 0

# Iterate through the program and tally the distances
for target in optimised_program:
    distance += rainbow[origin + target]
    origin = target

# Print the total distance
print(distance)