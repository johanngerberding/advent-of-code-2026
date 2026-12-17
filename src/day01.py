from collections import Counter

with open("../data/01/input.txt", "r") as fp:
    data = [int(el.strip()) for el in  fp]

c = Counter(data)
part1 = 1
for n in c.most_common(3):
   part1*= n[0]

print(f"Part 1: {part1}")

mc = c.most_common()
part2 = 1
for n in mc[-3:]:
    part2 *= n[0]

print(f"Part 2: {part2}")
