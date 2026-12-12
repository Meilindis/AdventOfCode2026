import os

cwd = os.getcwd()

class Fancy_Microwave:
    def __init__(self, instructions):
        # Input instructions
        self.instructions = instructions
        # Instructions and corresponding function names
        self.functions = {}

        # Outcomes of pressing 0-3 buttons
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
                self.functions[stripped] = "add"
            elif stripped == "oct":
                self.functions[stripped] = "octa"
            elif stripped == "bksp":
                self.functions[stripped] = "bksp"
            elif "*" in stripped:
                self.functions[stripped] = "mult"
            elif "/" in stripped:
                self.functions[stripped] = "div"
            elif "->" in stripped:
                self.functions[stripped] = "rep"
            else:
                break
    
    # ----------------------------------------------------------------
    # Functions that execute the microwave instructions

    def add_outcome(self, a):
        if a not in self.outcomes:
            self.outcomes.append(a)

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

    # Generate all possible outcomes when pressing zero to three buttons
    def push_three_buttons(self):
        self.add_outcome(0)
        for function in self.functions:
            self.temp_one = 0
            self.temp_one = eval("self." + self.functions[function])(self.temp_one, function)
            self.add_outcome(self.temp_one)
            for function in self.functions:
                self.temp_two = self.temp_one
                self.temp_two = eval("self." + self.functions[function])(self.temp_two, function)
                self.add_outcome(self.temp_two)
                for function in self.functions:
                    self.temp_three = self.temp_two
                    self.temp_three = eval("self." + self.functions[function])(self.temp_three, function)
                    self.add_outcome(self.temp_three)

    # Summarise the resulting values
    def get_final_result(self):
        output = 0
        for i in self.outcomes:
            output += i
        return output

# Read the file and store the values in memory        
with open(os.path.join(cwd, "inputs",'dag5ex.txt'), 'r') as f:
    instructions = f.read().split()

# Create a fancy microwave and execute the puzzle
chef_mike = Fancy_Microwave(instructions)
chef_mike.identify_instructions()
chef_mike.push_three_buttons()
print(chef_mike.get_final_result())
