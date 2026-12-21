def shortest_repeating_pattern(code):
    code_len = len(code)

    for pattern_len in range(1, code_len + 1):
        pattern = {}
        for i, char in enumerate(code):
            if char != '?':
                pos = i % pattern_len
                if pos in pattern and pattern[pos] != char:
                    break
                pattern[pos] = char
        else:
            return "".join(pattern.get(i, "r") for i in range(pattern_len))


barcodes = open("input.txt").read().split()

# Part 1:

part1_instr_count = sum( \
    len(shortest_repeating_pattern(code)) for code in barcodes)

print("Part 1: " + str(part1_instr_count) + " instructions.")


# Part 2:

part2_instr_count = len(shortest_repeating_pattern("".join(barcodes)))

print("Part 2: " + str(part2_instr_count) + " instructions.")

