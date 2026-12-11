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

region = [
"###################",
"#@#...#@....#@....#",
"#.#.#.#.###.#.#####",
"#...#.#.#.#.#.#...#",
"#.#####.#.#.#.#.#.#",
"#....S#...#S#...#S#",
"###################"]

# region = [
# "#########################",
# "#@..#.#@....#@..#.#@....#",
# "#.###.#.#####.#.#.#####.#",
# "#.....#.#...#.#.#.#.#...#",
# "#####.#.#.###.###.#.#.###",
# "#....S#....S#....S#....S#",
# "#########################"]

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

# Assumes each region has the same width
def split_region(region):
    width = len(region[0])
    for col in range(1, width):
        if all([row[col] == "#" for row in region]):
            section_width = col
            break
    num_sections = width // section_width
    sections = []
    for num_section in range(num_sections):
        section = []
        for row in region:
            sub_row = row[num_section * section_width:(num_section + 1) * section_width + 1]
            section.append(sub_row)
        sections.append(section)
    return sections

# Pathfinding several robots by broadcasting
def broadcast(region):
    sections = split_region(region)
    num_robots = len(sections)
    # Assume square sections
    section_size = len(sections[0])
    num_coords = 2 * num_robots
    # Ignore outer walls for encoding
    encoding_size = section_size - 2
    encoding_pwrs = [encoding_size ** n for n in range(num_coords)]
    
    def pos_to_encoding(pos):
        return sum([encoding_pwrs[n] * (pos[n] - 1) for n in range(num_coords)])

    def encoding_to_pos(encoding):
        return [(encoding // encoding_pwrs[n]) % encoding_size + 1 for n in range(num_coords)]

    # Heuristic is maximum taxi-cab distance
    def h_many(a, b):
        taxis = [abs(a[2 * n] - b[2 * n]) + abs(a[2 * n + 1] - b[2 * n + 1]) for n in range(num_robots)]
        return max(taxis)

    # Robots start at upper left corner
    start_pos = [1] * num_coords
    start_enc = pos_to_encoding(start_pos)
    # Shelter is at lower right corner
    goal_pos = [section_size - 2] * num_coords
    goal_enc = pos_to_encoding(goal_pos)

    open_set = {start_enc}
    f_score = {start_enc: h_many(start_pos, goal_pos)}
    g_score = {start_enc: 0}
    
    while len(open_set) > 0:
        f_scores = [f_score[enc] for enc in open_set]
        min_f = min(f_scores)
        min_encodings = [enc for enc in open_set if f_score[enc] == min_f]
        for current_enc in min_encodings:
            if current_enc == goal_enc:
                return min_f
            open_set.remove(current_enc)
            tentative_g_score = g_score[current_enc] + 1
            current_pos = encoding_to_pos(current_enc)

            for direction in [[-1, 0], [1, 0], [0, -1], [0, 1]]:
                neighbor_pos = current_pos.copy()
                for robot in range(num_robots):
                    rob_r, rob_c = current_pos[2 * robot] + direction[0], current_pos[2 * robot + 1] + direction[1]
                    if sections[robot][rob_r][rob_c] == "#":
                        continue
                    neighbor_pos[2 * robot] = rob_r
                    neighbor_pos[2 * robot + 1] = rob_c
                neighbor_enc = pos_to_encoding(neighbor_pos)
                if neighbor_enc == current_enc:
                    continue
                if neighbor_enc in g_score:
                    add_neighbor = tentative_g_score < g_score[neighbor_enc]
                else:
                    add_neighbor = True
                if add_neighbor:
                    g_score[neighbor_enc] = tentative_g_score
                    f_score[neighbor_enc] = tentative_g_score + h_many(neighbor_pos, goal_pos)
                    open_set.add(neighbor_enc)
    return None

def regions_mult(regions):
    return prod([broadcast(region) for region in regions])

# Takes about a minute, almost primarily from the region with a large number of robots
print(regions_mult(regions))
