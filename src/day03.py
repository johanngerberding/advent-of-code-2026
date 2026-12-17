one_square_maps = ["""#...#
.....
.....
.....
#...#""", 
""".#..#
.....
.....
.#..#
.....""",
""".....
.....
.##..
.##..
.....""",
"""#.###
.##.#
##.##
.#.#.
.##.#"""
]

two_square_maps = [
"""#..#
.##.
.##.
#..#""",
"""#...#
.....
..#.#
.....
#.#.#""",
"""#...#..
.......
..#...#
.......
#...#..
.......
..#...#""",
""".##..
.##.#
.....
#.##.
..##."""
]

def read_map(data):
    m = data.split()
    m = [[c for c in el] for el in m]
    return m 

def find_squares(m):
    x = len(m[0])
    y = len(m) 

    # algo for checking if we have squares 
    c = 0

    for i in range(x - 1):
        for j in range(y - 1):
            if m[j][i] == "#":
                steps = min(x-i, y-j)
                for k in range(1, steps ):
                    # print(f"i={i}, j={j}, k={k}")
                    r = m[j][i+k]
                    d = m[j+k][i]
                    diag = m[j+k][i+k]
                    if r == "#" and d == "#" and diag == "#":
                        c += 1 

    print(f"Number of squares: {c}")

for ma in one_square_maps:
    m = read_map(ma)
    find_squares(m)

for ma in two_square_maps:
    m = read_map(ma)
    find_squares(m)

five_squares_map = """#.#.#
.....
#.#.#
.....
#.#.#""" 

m = read_map(five_squares_map)
find_squares(m)

thirty_squares_map = """#####
#####
#####
#####
#####""" 

m = read_map(thirty_squares_map)
find_squares(m)


with open("../data/03/input.txt", "r") as fp: 
    data = fp.read() 

m = read_map(data)
find_squares(m)




