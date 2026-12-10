import numpy as np

with open("../data/day09.txt", "r") as file:
    mainboard = file.readlines()

mainboard = [row.strip("\n") for row in mainboard]

# mainboard = ["...#..",
# "......",
# "F...F.",
# "L..7..",
# "......",
# "...#.."]

# mainboard = [
# "..........",
# ".|.F..|...",
# "..|....-..",
# "...L.F-..J",
# "L...#...-.",
# ".....-...|",
# "..7#L..|..",
# "|.........",
# "..||..-.-.",
# ".........."]

# Part 1
rows = len(mainboard)
cols = len(mainboard[0])

directions = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1)
}

blocks = {
    "#": ["up", "down", "left", "right"],
    "F": ["down", "right"],
    "7": ["down", "left"],
    "L": ["up", "right"],
    "J": ["up", "left"],
    "|": ["left", "right"],
    "-": ["up", "down"],
    ".": []
}

connects = {
    "#": [],
    "F": ["up", "left"],
    "7": ["up", "right"],
    "L": ["down", "left"],
    "J": ["down", "right"],
    "|": ["up", "down"],
    "-": ["left", "right"],
    ".": []
}

def new_component_from_blocking(blocked):
    if "up" in blocked:
        if "down" in blocked:
            return "-"
        if "left" in blocked:
            return "F"
        if "right" in blocked:
            return "7"
    if "down" in blocked:
        if "left" in blocked:
            return "L"
        if "right" in blocked:
            return "J"
    # Both left and right
    return "|"

def new_component_from_connection(connected):
    if "up" in connected:
        if "down" in connected:
            return "|"
        if "left" in connected:
            return "J"
        if "right" in connected:
            return "L"
    if "down" in connected:
        if "left" in connected:
            return "7"
        if "right" in connected:
            return "F"
    # Both left and right
    return "-"

def blocked_directions(mainboard, row, col):
    blocked = []
    for direction, d in directions.items():
        drow = row + d[0]
        dcol = col + d[1]
        if drow < 0 or drow >= rows or dcol < 0 or dcol >= cols:
            blocked.append(direction)
            continue
        neighbor = mainboard[drow][dcol]
        neighbor_block = blocks[neighbor]
        if direction in neighbor_block:
            blocked.append(direction)
    return blocked

def infer_by_blocking(mainboard):
    mainboard_copy = mainboard.copy()

    for row in range(rows):
        for col in range(cols):
            if mainboard_copy[row][col] != ".":
                continue
            # Blocked directions
            blocked = blocked_directions(mainboard_copy, row, col)
            if len(blocked) == 2:
                new_row = list(mainboard[row])
                new_row[col] = new_component_from_blocking(blocked)
                mainboard[row] = "".join(new_row)
    return mainboard

def connected_directions(mainboard, row, col):
    connected = []
    for direction, d in directions.items():
        drow = row + d[0]
        dcol = col + d[1]
        if drow < 0 or drow >= rows or dcol < 0 or dcol >= cols:
            continue
        neighbor = mainboard[drow][dcol]
        neighbor_block = connects[neighbor]
        if direction in neighbor_block:
            connected.append(direction)
    return connected

def infer_by_connecting(mainboard):
    mainboard_copy = mainboard.copy()

    for row in range(rows):
        for col in range(cols):
            if mainboard_copy[row][col] != ".":
                continue
            # Connected directions
            connected = connected_directions(mainboard_copy, row, col)
            if len(connected) == 2:
                new_row = list(mainboard[row])
                new_row[col] = new_component_from_connection(connected)
                mainboard[row] = "".join(new_row)

    return mainboard

def infer_board(mainboard):
    # Preserve the input
    mainboard_copy = mainboard.copy()
    while True:
        original = mainboard_copy.copy()
        mainboard_copy = infer_by_blocking(mainboard_copy)
        mainboard_copy = infer_by_connecting(mainboard_copy)
        if mainboard_copy == original:
            break
    return(mainboard_copy)

mainboard = infer_board(mainboard)

base_print_time = {
    "#": 0,
    ".": 0,
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

def print_time(mainboard):
    print_time = 0
    for row in range(rows):
        for col in range(cols):
            component = mainboard[row][col]
            base = base_print_time[component]
            position_factor = row + 1 + col * 1000
            print_time += base * position_factor
    return(print_time)

print(print_time(mainboard))
