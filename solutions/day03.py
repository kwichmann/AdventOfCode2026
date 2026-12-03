import numpy as np

with open("../data/day03.txt", "r") as file:
    map = file.readlines()

map = [row.replace("\n", "") for row in map]

def boolean_row(row):
    return [c == "#" for c in row]

map = [boolean_row(row) for row in map]
map = np.matrix(map)

# Part 1
def squares(map):
    rows = map.shape[0]
    cols = map.shape[1]
    squares = 0
    for row in range(rows - 1):
        for col in range(cols - 1):
            if not map[row, col]:
                continue
            max_square = min(rows - row, cols - col)
            for size in range(1, max_square):
                squares += map[row + size, col] and map[row, col + size] and map[row + size, col + size]

    return squares

print(squares(map))

# Part 2
def rot_squares(map):
    rows = map.shape[0]
    cols = map.shape[1]
    squares = 0
    for row in range(rows - 1):
        for col in range(cols - 1):
            if not map[row, col]:
                continue
            max_square = min(rows - row, cols - col)
            for size in range(1, max_square):
                # Rotated corners:
                # (r + size, c + rot)
                # (r - rot, c + size)
                # (r + size - rot, c + size + rot)
                # Must have:
                # - Row must be non-negative
                # - Col must be less than cols
                max_rot = min(row + 1, cols - (col + size))
                for rot in range(max_rot):
                    squares += map[row + size, col + rot] and map[row - rot, col + size] and map[row + size - rot, col + size + rot]

    return squares

print(rot_squares(map))
