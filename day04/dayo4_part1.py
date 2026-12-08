import os

cwd = os.getcwd()

with open(os.path.join(cwd, "inputs",'dag4a.txt'), 'r') as f:
    # Read the file and store the values in memory
    barcodes = f.read().splitlines()

# Keep track of the number of instructions
tally = 0

# Check all barcodes
for barcode in barcodes:
    barcode_length = len(barcode)
    barcode_colours = []

    # Add the colours in the barcode to a list
    for char in barcode:
        if char != '?' and char not in barcode_colours:
            barcode_colours.append(char)
    no_of_colours = len(barcode_colours)

    # If there is a max of one colour present, you only need to repeat one colour, so one instruction
    if no_of_colours < 2:
        tally += 1
    else:
        subcode = barcode.strip('?')
        sub_length = len(subcode)
        compacted = list(subcode)
        instructions_found = False

        # Try to find the minimal length of the instructions
        while not instructions_found:
            for instruction_length in range(no_of_colours, sub_length + 1):
                for i, char in enumerate(compacted):
                    # If you're looking at a colour, check if it fits in the smaller (modulo) space
                    if char != '?':
                        if compacted[i%instruction_length] == '?' or compacted[i%instruction_length] == char:
                            compacted[i%instruction_length] = char
                            if i > i%instruction_length:
                                compacted[i] = '?'
                        # If it does not fit, the instruction_length is too short, so increase and start over
                        else: # Already another character in place
                            compacted = list(subcode)
                            break
                        # Once you've looked at/moved the whole barcode and not found problems, it's solved
                        if i == sub_length - 1:
                            tally += instruction_length
                            instructions_found = True
                            break
                if instructions_found:
                    break

                    
print(tally)
