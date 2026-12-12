with open("../data/day11.txt", "r") as file:
    program = file.readlines()

program = [line.strip("\n").split() for line in program]

# Part 1
def execute_code(line, acc):
    # If statement?
    if len(line) > 5:
        if line[7] == "<":
            # If *not* true, don't change acc
            if acc >= int(line[8]):
                return acc
        if line[7] == ">":
            # If *not* true, don't change acc
            if acc <= int(line[8]):
                return acc
    if line[2] == "acc":
        acc += int(line[4])
    # Else, we must be in the subtraction case
    else:
        acc = int(line[2]) - acc
    return acc

acc = 2026

for line in program:
    acc = execute_code(line, acc)

print(acc)
