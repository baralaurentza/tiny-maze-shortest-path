import glob
import os
import sys


# Breadth-first layers: first time the goal appears, steps is shortest.
def solve(data):
    tokens = data.split()
    out = []
    i = 1
    for _ in range(int(tokens[0])):
        rows, cols = map(int, tokens[i:i + 2])
        grid = "#".join(tokens[i + 2:i + 2 + rows])
        i += 2 + rows
        width = cols + 1
        frontier = {grid.find("S")}
        goal = grid.find("E")
        seen = set(frontier)
        steps = 0
        while frontier and goal not in frontier:
            frontier = {
                y
                for x in frontier
                for y in (x - width, x + width, x - 1, x + 1)
                if 0 <= y < len(grid)
                and grid[y] != "#"
                and y not in seen
            }
            seen |= frontier
            steps += 1
        out.append(str(steps if goal in frontier else -1))
    return "\n".join(out)


paths = glob.glob("/input/*.in")
if paths:
    os.makedirs("/output", exist_ok=True)
    for path in paths:
        name = os.path.basename(path)[:-3] + ".out"
        with open(path) as src, open("/output/" + name, "w") as dst:
            dst.write(solve(src.read()))
else:
    print(solve(open(sys.argv[1]).read() if sys.argv[1:] else sys.stdin.read()))
