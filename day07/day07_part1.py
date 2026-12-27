import os
from enum import Enum

cwd = os.getcwd()

# Read the file and store the values in memory        
with open(os.path.join(cwd, "inputs",'dag7ex.txt'), 'r') as f:
    instructions = f.read().splitlines()

instruction_set = {}

class InstructionType(Enum):
    AT = 1
    BETWEEN = 2
    FROM = 3

class Node:
    def __init__(self, left_child, right_child, operator, leaf, value):
        self.left = left_child
        self.right = right_child
        self.operator = operator
        self.isleaf = leaf
        self.value = value

def parse_instruction(instruction):
    words = instruction.split()
    instructiontype = None
    leftchild = None
    rightchild = None
    isleaf = False
    value = None
    if 'at' in instruction:
        instructiontype = InstructionType.AT
        value = words[3]
        isleaf = True
    elif 'between' in instruction:
        instructiontype = InstructionType.BETWEEN
        leftchild = words[3]
        rightchild = words[5]
    elif 'from' in instruction:
        instructiontype = instruction_type.FROM
        leftchild = words[4]
        value = words[2]
    return Node(leftchild, rightchild, instructiontype, isleaf, value)

# Find SHOVEL instruction. Use as the starting point.
for instruction in instructions:
    if 'SHOVEL' in instruction:
        root = parse_instruction(instruction)
        print(root)
# Parse the SHOVEL instruction and substitute its component(s) with the referenced instructions. 
# Keep parsing child nodes recursively.
# Create a binary expression tree and solve it. 
