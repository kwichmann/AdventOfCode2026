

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
