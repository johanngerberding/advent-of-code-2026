from collections import Counter

PATTERN = "roygbv"

def distance(a: str, b: str) -> int:
    pos_a = PATTERN.index(a)
    pos_b = PATTERN.index(b)
    if pos_b > pos_a: 
        result = pos_b - pos_a 
    else:  
        result = len(PATTERN) - abs(pos_b - pos_a)
    return result 


def run(data) -> int:
    result = distance(PATTERN[0], data[0]) 
    for i in range(len(data) - 1): 
        result += distance(data[i], data[i + 1])
    return result 

with open("../data/02/input.txt", "r") as fp: 
    data = fp.readlines()[0]

part1 = run(data)
print(f"Part 1: {part1}")

curr = PATTERN[0]

distances = {}
for a in PATTERN:
    distances[a] = sorted({b: distance(a, b) for b in PATTERN}.items(), key=lambda item: item[1], reverse=True)

c = Counter(data)
part2 = 0
while len(c) > 0:
    dsts = distances[curr]
    for dst in dsts:
        if dst[0] in c:
            new_curr, val = dst
            break
    part2 += val
    if c[new_curr] > 1:
        c[new_curr] -= 1
    else:
        c.pop(new_curr, None)
    curr = new_curr

print(f"Part 2: {part2}")
