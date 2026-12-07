import numpy as np
from math import sqrt

with open("../data/day06.txt", "r") as file:
    connections = file.readlines()

# Part 1
def process_connection(connection):
    connection = connection.strip("\n")
    connection = connection.split("-")
    id = int(connection[0])
    neighbors = connection[1].split(",")
    neighbors = [int(neighbor) for neighbor in neighbors]
    return [id, neighbors]

connections = [process_connection(connection) for connection in connections]

lights = {}

for connection in connections:
    id = connection[0]
    neighbors = connection[1]
    if id in lights:
        lights[id].update(neighbors)
    else:
        lights[id] = set(neighbors)
    for neighbor in neighbors:
        if neighbor in lights:
            lights[neighbor].add(id)
        else:
            lights[neighbor] = set([id])

# Save for use in part 2
lights_copy = lights.copy()

# Peeling the onion
def peel(lights):
    outer_layer = [id for id, neighbors in lights.items() if len(neighbors) < 4]
    lights = {id: neighbors for id, neighbors in lights.items() if not id in outer_layer}
    for id in lights.keys():
        lights[id] = lights[id].difference(outer_layer)
    return lights

while len(lights) > 1:
    lights = peel(lights)

center = list(lights)[0]

print(center)

# Part 2
lights = lights_copy

size = int(sqrt(len(lights)))
map = np.full((size, size), 0)

# Pick a corner for upper left
corners = [id for id, neighbors in lights.items() if len(neighbors) == 2]
corner = corners[0]
map[0, 0] = corner

# Pick a neighbor for the adjacent light
neighbor = list(lights[corner])[0]
map[0, 1] = neighbor

visited = {corner, neighbor}

# Fill in rest of first row
for col in range(2, size):
    left = map[0, col - 1]
    left_neighbors = lights[left]
    left_neighbors = left_neighbors.difference(visited)
    current = [id for id in left_neighbors if len(lights[id]) != 4][0]
    map[0, col] = current
    visited.add(current)

# Fill in rest of map
for row in range(1, size):
    for col in range(size):
        up = map[row - 1, col]
        up_neighbors = lights[up]
        up_neighbors = up_neighbors.difference(visited)
        current = list(up_neighbors)[0]
        map[row, col] = current
        visited.add(current)

def find(id):
    coord = np.where(map == id)
    return np.matrix(coord)

m1 = find(1)
m2 = find(2)
m3 = find(3)

M = np.concat((m1, m2, m3), axis = 1)

c1 = np.matrix([[47], [30]])
c2 = np.matrix([[29], [59]])
c3 = np.matrix([[56], [35]])

C = np.concat((c1, c2, c3), axis = 1)

# We have: C = AM + b (broadcasting b)
# Hence C - AM for a possible transformation matrix A should have equal columns, b

# Putting into function to avoid for loop break clutter
def getAb():
    for mirror_x in [-1, 1]:
        for mirror_y in [-1, 1]:
            # Don't switch x and y
            A = np.matrix([[mirror_x, 0], [0, mirror_y]])
            B = C - A @ M
            if np.all(B == B[:, [0]]):
                b = B[:, 0]
                return A, b

            # Switch x and y
            A = np.matrix([[0, mirror_y], [mirror_x, 0]])
            B = C - A @ M
            if np.all(B == B[:, [0]]):
                b = B[:, 0]
                return A, b

A, b = getAb()

m2026 = find(2026)

print(A @ m2026 + b)
