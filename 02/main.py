pattern = "roygbv"

def calc_distance(waypoints):
    distance = 0
    pos = 0
    for next_waypoint in waypoints:
        while True:
            pos = (pos + 1) % len(pattern)
            distance += 1
            if pos == pattern.index(next_waypoint):
                break
    return distance

input_string = open("input.txt").read()

print("part 1 answer: " + str(calc_distance(input_string)))

rearrange_ranking = "rvbgyo"

rearranged_input_string = sorted(input_string, \
    key=lambda x: rearrange_ranking.index(x))

print("part 2 answer: " + str(calc_distance(rearranged_input_string)))

