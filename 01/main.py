import math

input_text = open("input.txt").read()

ids = list(map(int, input_text.split()))
ids.sort()

counts = {}
for id in ids:
    counts[id] = counts.get(id, 0) + 1

sorted_ids = list(dict( \
    sorted(counts.items(), key=lambda item: item[1])).keys())

top3_prod = math.prod(sorted_ids[-3:])
bottom3_prod = math.prod(sorted_ids[:3])

print("part 1 answer: " + str(top3_prod) + \
    "\npart 2 answer: " + str(bottom3_prod))

