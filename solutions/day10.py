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
    return abs(a[0] - b[0]) + abs(b[1] - b[1])

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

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


    # // Open set is empty but goal was never reached
    return None

# region = [
# "###################",
# "#@#...#@....#@....#",
# "#.#.#.#.###.#.#####",
# "#...#.#.#.#.#.#...#",
# "#.#####.#.#.#.#.#.#",
# "#....S#...#S#...#S#",
# "###################"]

# Assumes all robots are in their seprate section of the region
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