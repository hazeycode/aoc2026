input_text = open("input.txt").read()

lines = input_text.splitlines()

num_squares = 0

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
                    num_squares += 1

print(str(num_squares) + " squares")

