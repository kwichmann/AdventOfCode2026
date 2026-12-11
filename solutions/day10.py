import numpy as np
from math import prod

with open("../data/day10.txt", "r") as file:
    map = file.readlines()

map = [row.strip("\n") for row in map]

# Part 1
regions = []
region = []
for row in map:
    if row == "":
        regions.append(region)
        region = []
    else:
        region.append(row)
regions.append(region)

# Heuristic is taxi-cab distance
def h(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

# Adapted from https://en.wikipedia.org/wiki/A*_search_algorithm
def a_star(region, start, goal):
    open_set = [start]
    # came_from = []

    rows = len(region)
    cols = len(region[0])

    infinity = 1000

    g_score = np.full((rows, cols), infinity)
    g_score[start[0], start[1]] = 0
    f_score = np.full((rows, cols), infinity)
    f_score[start[0], start[1]] = h(start, goal)

    while len(open_set) > 0:
        f_scores = [f_score[point[0], point[1]] for point in open_set]
        min_f = min(f_scores)
        min_points = [point for point in open_set if f_score[point[0], point[1]] == min_f]
        for current in min_points:
            if current[0] == goal[0] and current[1] == goal[1]:
                return min_f

            open_set.remove(current)

            tentative_g_score = g_score[current[0], current[1]] + 1
            for direction in directions:
                row = current[0] + direction[0]
                col = current[1] + direction[1]
                if row < 0 or row >= rows or col < 0 or col >= cols:
                    continue
                if region[row][col] == "#":
                    continue
                if tentative_g_score < g_score[row, col]:
                    g_score[row, col] = tentative_g_score
                    f_score[row, col] = tentative_g_score + h((row, col), goal)
                    neighbor = (row, col)
                    if not neighbor in open_set:
                        open_set.append(neighbor)
    return None

# region = [
# "###################",
# "#@#...#@....#@....#",
# "#.#.#.#.###.#.#####",
# "#...#.#.#.#.#.#...#",
# "#.#####.#.#.#.#.#.#",
# "#....S#...#S#...#S#",
# "###################"]

# region = [
# "#########################",
# "#@..#.#@....#@..#.#@....#",
# "#.###.#.#####.#.#.#####.#",
# "#.....#.#...#.#.#.#.#...#",
# "#####.#.#.###.###.#.#.###",
# "#....S#....S#....S#....S#",
# "#########################"]

# region = [
# "#####",
# "#@#@#",
# "#.#.#",
# "#.#.#",
# "#S#S#",
# "#####"
# ]

# Assumes all robots are in their seperate section of the region
def robot_moves(region):
    robots = []
    shelters = []
    for row, line in enumerate(region):
        for col, char in enumerate(line):
            if char == "@":
                robots.append((row, col))
            if char == "S":
                shelters.append((row, col))
    moves = []
    for robot in robots:
        dists = [(n, a_star(region, robot, shelter)) for n, shelter in enumerate(shelters)]
        dists = [dist for dist in dists if not dist[1] is None]
        min_dist = min([dist[1] for dist in dists])
        moves.append(min_dist)
    return moves

print(prod(([(sum(robot_moves(region))) for region in regions])))

# Part 2

# Heuristic is minimum taxi-cab distance
def h_many(a, b):
    return min(abs(a - b).sum(axis=1))

broadcast_directions = [
    np.array([-1, 0]),
    np.array([1, 0]),
    np.array([0, -1]),
    np.array([0, 1])
]

def pretty_region(region, robot_pos):
    for row_num, row in enumerate(region):
        mod_row = row.replace("@", ".")
        for n in range(robot_pos.shape[0]):
            if robot_pos[n, 0] == row_num:
                mod_row = list(mod_row)
                mod_row[robot_pos[n, 1]] = "@"
                mod_row = "".join(mod_row)
        print(mod_row)

def reconstruct_path(came_from, current):
    total_path = [current]
    while current in came_from:
        current = came_from[current]
        total_path.insert(0, current)
    return total_path

# Starts and goals are 2 dimensional arrays, the first dimension indexing robots
def broadcast(region, starts, goals):
    rows = len(region)
    cols = len(region[0])
    num_robots = starts.shape[0]
    if num_robots != goals.shape[0]:
        print("Starts and goals must have same length")
        return None

    open_set = {tuple(starts.flatten())}
    came_from = {}
    f_score = {tuple(starts.flatten()): h_many(starts, goals)}
    g_score = {tuple(starts.flatten()): 0}
    
    while len(open_set) > 0:
        f_scores = [f_score[point] for point in open_set]
        min_f = min(f_scores)
        min_points = [point for point in open_set if f_score[point] == min_f]
        for current in min_points:
            if current == tuple(goals.flatten()):
                return reconstruct_path(came_from, current)

            open_set.remove(current)
            tentative_g_score = g_score[current] + 1
            current_np = np.array(current).reshape((num_robots, 2))

            for direction in broadcast_directions:
                robot_pos = current_np + direction
                free_passages = [region[pos[0]][pos[1]] != "#" for pos in robot_pos]
                if sum(free_passages) == 0:
                    continue
                robot_pos = current_np + np.outer(np.array(free_passages), direction)
                robot_pos_tup = tuple(robot_pos.flatten())
                if robot_pos_tup in g_score:
                    add_open = tentative_g_score < g_score[robot_pos_tup]
                else:
                    add_open = True
                if add_open:
                    came_from[robot_pos_tup] = current
                    g_score[robot_pos_tup] = tentative_g_score
                    f_score[robot_pos_tup] = tentative_g_score + h_many(robot_pos, goals)
                    open_set.add(robot_pos_tup)
    return None



def split_region(region):
    dividers = []
    for col in range(len(region[0])):
        if all([row[col] == "#" for row in region]):
            dividers.append(col)
    num_sections = len(dividers) - 1
    starts = np.zeros((num_sections, 2), dtype = int)
    goals = np.zeros((num_sections, 2), dtype = int)
    for section in range(len(dividers) - 1):
        left = dividers[section]
        right = dividers[section + 1]
        for row_num, row in enumerate(region):
            for col in range(left, right):
                if row[col] == "@":
                    starts[section, 0] = row_num
                    starts[section, 1] = col
                if row[col] == "S":
                    goals[section, 0] = row_num
                    goals[section, 1] = col
    return {"starts": starts, "goals": goals}

def num_instructions(region):
    split = split_region(region)
    path = broadcast(region, split["starts"], split["goals"])
    return len(path) - 1

def regions_mult(regions):
    return prod([num_instructions(region) for region in regions])

print(regions_mult(regions))
