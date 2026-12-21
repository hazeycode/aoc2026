input_text = open("input.txt").read()

lines = input_text.splitlines()

# Part 1:

num_orth_squares = 0

for start_y, line in enumerate(lines[:-1]):
    for start_x, start in enumerate(line[:-1]):
        if start != '#':
            continue
        for end_x in range(start_x + 1, len(line)):
            if line[end_x] != '#':
                continue
            width = end_x - start_x
            end_y = start_y + width
            if len(lines) > end_y \
                and lines[end_y][start_x] == '#' \
                and lines[end_y][end_x] == '#':
                    num_orth_squares += 1

print("Part 1: " + str(num_orth_squares) + " orthogonal squares")


# Part 2:

# Build set of all tree locations
locations = [
    (y, x)
    for y, line in enumerate(lines)
    for x, char in enumerate(line)
    if char == "#"
]

num_rot_squares = 0

for i, (start_y, start_x) in enumerate(locations):
    for end_y, end_x in locations[i + 1:]:

        dy = end_y - start_y
        dx = end_x - start_x

        for side in (-1, 1):
            y1, x1 = (start_y - side * dx, start_x + side * dy)
            y2, x2 = (end_y - side * dx, end_x + side * dy)

            if y1 < 0 or y1 >= len(lines):
                continue
            if x1 < 0 or x1 >= len(lines[y1]):
                continue
            if y2 < 0 or y2 >= len(lines):
                continue
            if x2 < 0 or x2 >= len(lines[y2]):
                continue

            if lines[y1][x1] != '#' or lines[y2][x2] != '#':
                continue

            corners = (
                (start_y, start_x),
                (end_y, end_x),
                (y1, x1),
                (y2, x2),
            )
            if (start_y, start_x) == min(corners) \
                and (end_y, end_x) < (y1, x1):
                    num_rot_squares += 1

print("Part 2: " + str(num_rot_squares) + " squares")

