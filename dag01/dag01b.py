import os

cwd = os.getcwd()

with open(os.path.join(cwd, "inputs",'dag1a.txt'), 'r') as f:
    # Read the file and store the values in memory
    identifiers = f.read().splitlines()

    # Create a dictionary containing each unique value and the number of times it occurs
    occurrences = {}
    for identifier in identifiers:
        if int(identifier) in occurrences:
            occurrences[int(identifier)] += 1
        else:
            occurrences[int(identifier)] = 1

    # Find the three identifiers that occur most often
    sorted = {v: occurrences[v] for v in sorted(occurrences, key=occurrences.get, reverse=False)}

    # Find the answer
    result = list(sorted.keys())[0] * list(sorted.keys())[1] * list(sorted.keys())[2]
print(result)