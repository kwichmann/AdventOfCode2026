rooms = {}
with open("../data/day12.txt", "r") as file:
    while True:
        name = file.readline().split('"')[1]
        file.readline()
        
        recursive = []
        while True:
            row = file.readline()
            if row == "\n":
                break
            recursive.append(row.strip("\n"))

        mundane = []
        while True:
            row = file.readline()
            if row == "\n" or row == "":
                break
            mundane.append(row.strip("\n"))

        rooms[name] = {"recursive": recursive, "mundane": mundane}

        maybe_last_line = file.readline()
        if not maybe_last_line:
            break
    
# Heuristic is taxi-cab distance
def h(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# Adapted from https://en.wikipedia.org/wiki/A*_search_algorithm
def a_star(region, start_pos, goal_pos):
    # Assume region to be square
    region_size = len(region)

    def pos_to_enc(pos):
        return region_size * pos[0] + pos[1]

    def enc_to_pos(enc):
        return [enc // region_size, enc % region_size]

    start_enc = pos_to_enc(start_pos)
    goal_enc = pos_to_enc(goal_pos)

    open_set = {start_enc}
    f_score = {start_enc: h(start_pos, goal_pos)}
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
            current_pos = enc_to_pos(current_enc)

            for direction in [[-1, 0], [1, 0], [0, -1], [0, 1]]:
                neighbor_r, neighbor_c = current_pos[0] + direction[0], current_pos[1] + direction[1]
                if neighbor_r < 0 or neighbor_r >= region_size or neighbor_c < 0 or neighbor_c >= region_size:
                    continue
                if region[neighbor_r][neighbor_c] == "#":
                    continue
                neighbor_pos = [neighbor_r, neighbor_c]
                neighbor_enc = pos_to_enc(neighbor_pos)
                if neighbor_enc in g_score:
                    add_neighbor = tentative_g_score < g_score[neighbor_enc]
                else:
                    add_neighbor = True
                if add_neighbor:
                    g_score[neighbor_enc] = tentative_g_score
                    f_score[neighbor_enc] = tentative_g_score + h(neighbor_pos, goal_pos)
                    open_set.add(neighbor_enc)
    return None


room_names = list(rooms.keys())

room_size = len(rooms[room_names[0]]["recursive"])
middle = room_size // 2

UP, DOWN, LEFT, RIGHT = 1, 2, 4, 8

mundane_paths = {}
for room_name in room_names:
    dist_dict = {}
    for pair in [[UP, DOWN], [UP, LEFT], [UP, RIGHT], [DOWN, LEFT], [DOWN, RIGHT], [LEFT, RIGHT]]:
        start = [middle, middle]
        goal = [middle, middle]
        if pair[0] == UP:
            start[0] = 0
        if pair[1] == UP:
            goal[0] = 0
        if pair[0] == DOWN:
            start[0] = room_size - 1
        if pair[1] == DOWN:
            goal[0] = room_size - 1
        if pair[0] == LEFT:
            start[1] = 0
        if pair[1] == LEFT:
            goal[1] = 0
        if pair[0] == RIGHT:
            start[1] = room_size - 1
        if pair[1] == RIGHT:
            goal[1] = room_size - 1
        distance = a_star(rooms[room_name]["mundane"], start, goal)
        dist_dict[pair[0] | pair[1]] = distance
    mundane_paths[room_name] = dist_dict

# Start/goal positions have an additional coodinate
# Corresponding to side (UP, DOWN, LEFT, RIGHT)
def a_star_recursive(recursive, paths, start_pos, goal_pos):
    # Assume region to be square
    region_size = len(recursive)

    def pos_to_enc(pos):
        return region_size ** 2 * pos[2] + region_size * pos[0] + pos[1]

    def enc_to_pos(enc):
        return [enc // region_size % region_size, enc % region_size, enc // region_size ** 2] 
    
    start_enc = pos_to_enc(start_pos)
    goal_enc = pos_to_enc(goal_pos)

    open_set = {start_enc}
    f_score = {start_enc: h(start_pos, goal_pos)}
    g_score = {start_enc: 0}
    
    while len(open_set) > 0:
        f_scores = [f_score[enc] for enc in open_set]
        min_f = min(f_scores)
        min_encodings = [enc for enc in open_set if f_score[enc] == min_f]
        for current_enc in min_encodings:
            if current_enc == goal_enc:
                return min_f
            open_set.remove(current_enc)
            current_pos = enc_to_pos(current_enc)

            for direction in [UP, DOWN, LEFT, RIGHT]:
                neighbor_pos = current_pos.copy()
                change_room = False
                if direction == current_pos[2]:
                    if direction == UP:
                        if current_pos[0] == 0:
                            continue
                        if current_pos[2] == UP:
                            neighbor_pos[0] = current_pos[0] - 1
                            neighbor_pos[2] = DOWN
                            change_room = True
                    if direction == DOWN:
                        if current_pos[0] == region_size - 1:
                            continue
                        if current_pos[2] == DOWN:
                            neighbor_pos[0] = current_pos[0] + 1
                            neighbor_pos[2] = UP
                            change_room = True
                    if direction == LEFT:
                        if current_pos[1] == 0:
                            continue
                        if current_pos[2] == LEFT:
                            neighbor_pos[1] = neighbor_pos[1] - 1
                            neighbor_pos[2] = RIGHT
                            change_room = True
                    if direction == RIGHT:
                        if current_pos[1] == region_size - 1:
                            continue
                        if current_pos[2] == RIGHT:
                            neighbor_pos[1] = current_pos[1] + 1
                            neighbor_pos[2] = LEFT
                            change_room = True
                # Move inside room
                if change_room:
                    tentative_g_score = g_score[current_enc] + 1
                # Internal movement
                else:
                    dist = paths[recursive[current_pos[0]][current_pos[1]]][current_pos[2] | direction]
                    if dist is None:
                        continue
                    neighbor_pos[2] = direction
                    tentative_g_score = g_score[current_enc] + dist
                neighbor_enc = pos_to_enc(neighbor_pos)
                if neighbor_enc in g_score:
                    add_neighbor = tentative_g_score < g_score[neighbor_enc]
                else:
                    add_neighbor = True
                if add_neighbor:
                    g_score[neighbor_enc] = tentative_g_score
                    f_score[neighbor_enc] = tentative_g_score + h(neighbor_pos, goal_pos)
                    open_set.add(neighbor_enc)
    return None

# Assumes that the shortest path between two rooms (if any) is always is at the same
# place on the relevant side
def recurse_paths(paths):
    recursive_paths = {}
    for room_name in room_names:
        dist_dict = {}
        for pair in [[UP, DOWN], [UP, LEFT], [UP, RIGHT], [DOWN, LEFT], [DOWN, RIGHT], [LEFT, RIGHT]]:
            if pair[0] == UP:
                start = [0, room_size // 2, 1]
            if pair[1] == UP:
                goal = [0, room_size // 2, 1]
            if pair[0] == DOWN:
                start = [room_size - 1, room_size // 2, 2]
            if pair[1] == DOWN:
                goal = [room_size - 1, room_size // 2, 2]
            if pair[0] == LEFT:
                start = [room_size // 2, 0, 4]
            if pair[1] == LEFT:
                goal = [room_size // 2, 0, 4]
            if pair[0] == RIGHT:
                start = [room_size // 2, room_size - 1, 8]
            if pair[1] == RIGHT:
                goal = [room_size // 2, room_size - 1, 8]
            dist_dict[pair[0] | pair[1]] = a_star_recursive(rooms[room_name]["recursive"], paths, start, goal)
        recursive_paths[room_name] = dist_dict
    return recursive_paths

paths = mundane_paths
for i in range(9):
    paths = recurse_paths(paths)

print(paths["T"][LEFT | RIGHT])
