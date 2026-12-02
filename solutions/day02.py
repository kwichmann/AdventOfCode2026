import pandas as pd

with open("../data/day02.txt", "r") as file:
    instructions = file.readline().strip("\n")

# Part 1
waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

ins_list = [waypoints[i] for i in instructions]

def get_position(ins_list):
    current_pos = 0
    for ins in ins_list:
        rainbow = current_pos // 6
        col_pos = current_pos % 6
        if ins > col_pos:
            current_pos = rainbow * 6 + ins
        else:
            current_pos = (rainbow + 1) * 6 + ins
    return current_pos

print(get_position(ins_list))

# Part 2
color_count = pd.Series(ins_list).value_counts()

new_ins_list = color_count[0] * [0]
new_ins_list += color_count[5] * [5]
new_ins_list += color_count[4] * [4]
new_ins_list += color_count[3] * [3]
# new_ins_list += color_count[2] * "y" - No yellow!
new_ins_list += color_count[1] * [1]

print(get_position(new_ins_list))
