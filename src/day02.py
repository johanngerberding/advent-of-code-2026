
PATTERN = "roygbv"

def distance(a: str, b: str) -> int:
    pos_a = PATTERN.index(a)
    pos_b = PATTERN.index(b)
    if pos_b > pos_a: 
        result = pos_b - pos_a 
    else:  
        result = len(PATTERN) - abs(pos_b - pos_a)
    return result 


def run(data):
    result = distance(PATTERN[0], data[0]) 
    for i in range(len(data) - 1): 
        result += distance(data[i], data[i + 1])
    print(result)

example = "vbgyor"
run(example)

with open("../data/02/input.txt", "r") as fp: 
    data = fp.readlines()[0]

run(data)


