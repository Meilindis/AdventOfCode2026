import os
import sys

cwd = os.getcwd()
sys.setrecursionlimit(4000)

class Fancy_Microwave:
    def __init__(self, instructions):
        # Input instructions
        self.instructions = instructions

        # Buttons and corresponding function names
        self.buttons = {}

        # Outcomes of pressing the buttons
        self.outcomes = []

        # Variables that store the (intermediate) values when pressing buttons
        self.temp_one = 0
        self.temp_two = 0
        self.temp_three = 0

    # Save the (stripped) instruction together with corresponding function name
    def identify_instructions(self):
        for instruction in self.instructions:
            stripped = instruction.strip('[]')
            if stripped.isdigit():
                self.buttons[stripped] = "add"
            elif stripped == "oct":
                self.buttons[stripped] = "octa"
            elif stripped == "bksp":
                self.buttons[stripped] = "bksp"
            elif "*" in stripped:
                self.buttons[stripped] = "mult"
            elif "/" in stripped:
                self.buttons[stripped] = "div"
            elif "->" in stripped:
                self.buttons[stripped] = "rep"
            else:
                break
    
    # ----------------------------------------------------------------
    # Functions that execute the microwave instructions

    def add(self, a, instruction): # int a, string b (but is a number)
        return int(str(a) + instruction)

    def octa(self, a, instruction): # convert int a to octal
        return int(format(a, 'o'))

    def bksp(self, a, instruction):
        if a > 9:
            return int(str(a)[:-1])
        else:
            return 0

    def mult(self, a, instruction):
        return a * int(instruction[1]) # Assuming the number in the instruction is a single digit

    def div(self, a, instruction):
        return a // int(instruction[1]) # Assuming the number in the instruction is a single digit

    def rep(self, a, instruction):
        temp = list(str(a))
        orig = instruction[0]
        repl = instruction[3] 
        for i, char in enumerate(temp):
            if char == orig:
                temp[i] = repl
        replaced_string = "".join(temp)
        return int(replaced_string)

    # ---------------------------------------------------------------------

    # Generate all possible outcomes when pressing any number of buttons
    def push_buttons(self, val):
        for button in self.buttons:
            temp = eval("self." + self.buttons[button])(val, button)
            if temp < 10000:
                if temp not in self.outcomes:
                    self.outcomes.append(temp)
                    self.push_buttons(temp)


    # Summarise the resulting values
    def get_final_result(self):
        output = 0
        for i in self.outcomes:
            output += i
        return output

# Read the file and store the values in memory        
with open(os.path.join(cwd, "inputs",'dag5.txt'), 'r') as f:
    instructions = f.read().split()

# Create a fancy microwave and execute the puzzle
chef_mike = Fancy_Microwave(instructions)
chef_mike.identify_instructions()
chef_mike.push_buttons(0)
print("Total: " + str(chef_mike.get_final_result()))

