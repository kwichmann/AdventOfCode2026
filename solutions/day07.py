with open("../data/day07.txt", "r") as file:
    instructions = file.readlines()

instructions = [instruction.strip("\n").split() for instruction in instructions]

# Part 1
def find(location):
    instruction = [instruction for instruction in instructions if instruction[0] == location][0]
    if instruction[2] == "at":
        coords = instruction[3].split(",")
        return (int(coords[0]), int(coords[1]))
    if instruction[3] == "from":
        base_object = instruction[4]
        base = find(base_object)
        offset = instruction[2].split(",")
        return (base[0] + int(offset[0]), base[1] + int(offset[1]))
    if instruction[2] == "between":
        location1, location2 = instruction[3], instruction[5]
        position1, position2 = find(location1), find(location2)
        return ((position1[0] + position2[0]) // 2, (position1[1] + position2[1]) // 2)            
            
print(find("SHOVEL"))
