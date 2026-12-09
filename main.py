"""Fast shortest-path solver for batches of grid mazes.

Reads a batch from /input/<id>.in (the only file in /input) and writes one
answer per maze to /output/<id>.out. The two directories are taken from
MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR when the grader sets them, else
/input and /output. When /input holds no file, reads the
batch from standard input and prints the answers (the listing's free-sample
check). Each answer is the minimum number of 4-directional steps from 'S'
to 'E', or -1 when unreachable.

Method: breadth-first search over a flat grid padded with walls, level by
level, with an index-headed list as the queue and visited cells marked as
walls in the grid itself. No per-cell object allocation.
"""

import sys
from os import environ, listdir, makedirs
from os.path import join

WALL = 35  # ord('#')

# The grader mounts the case input and the output directory at /input and
# /output in its sandbox, and names them in the environment as
# MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR (on the process driver those are
# host directories instead). Read the mounts from the environment, falling
# back to the sandbox paths.
INPUT_DIR = environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def bfs(grid, width, start, goal):
    """Shortest distance from start to goal on the padded flat grid.

    Visited cells are marked as walls in the grid itself, so each neighbour
    needs a single check. The queue is an index-headed list, level by level.
    """
    grid[start] = WALL
    queue = [start]
    append = queue.append
    head = 0
    dist = 0
    while head < len(queue):
        dist += 1
        end = len(queue)
        while head < end:
            cell = queue[head]
            head += 1
            nb = cell - 1
            if nb == goal:
                return dist
            if grid[nb] != WALL:
                grid[nb] = WALL
                append(nb)
            nb = cell + 1
            if nb == goal:
                return dist
            if grid[nb] != WALL:
                grid[nb] = WALL
                append(nb)
            nb = cell - width
            if nb == goal:
                return dist
            if grid[nb] != WALL:
                grid[nb] = WALL
                append(nb)
            nb = cell + width
            if nb == goal:
                return dist
            if grid[nb] != WALL:
                grid[nb] = WALL
                append(nb)
    return -1


def solve(data):
    """Solve every maze in one input batch; return a list of answers."""
    tokens = data.split()
    if not tokens:
        return []
    total = int(tokens[0])
    pos = 1
    answers = []
    for _ in range(total):
        rows = int(tokens[pos])
        cols = int(tokens[pos + 1])
        pos += 2
        width = cols + 2
        grid = bytearray(b"#" * (width * (rows + 2)))
        start = goal = -1
        for r in range(rows):
            line = tokens[pos]
            pos += 1
            base = (r + 1) * width + 1
            grid[base:base + cols] = line
            j = line.find(b"S")
            if j >= 0:
                start = base + j
            j = line.find(b"E")
            if j >= 0:
                goal = base + j
        answers.append(bfs(grid, width, start, goal))
    return answers


def main():
    try:
        names = [n for n in listdir(INPUT_DIR) if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(join(INPUT_DIR, name), "rb") as f:
            data = f.read()
        answers = solve(data)
        makedirs(OUTPUT_DIR, exist_ok=True)
        stem = name[:-3]
        with open(join(OUTPUT_DIR, stem + ".out"), "wb") as f:
            f.write(b"\n".join(str(a).encode() for a in answers) + b"\n")
    else:
        data = sys.stdin.buffer.read()
        answers = solve(data)
        sys.stdout.write("\n".join(str(a) for a in answers))
        if answers:
            sys.stdout.write("\n")


if __name__ == "__main__":
    main()
