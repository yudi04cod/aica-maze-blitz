# Aica Maze Blitz

[![64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/yudi04cod/aica-maze-blitz/rank.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/yudi04cod/aica-maze-blitz/reward.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fast Python 3.13 shortest-path solver for the [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) competition on [make.fun](https://make.fun).

`main.py` reads a batch of grid mazes from `/input/<id>.in` and writes one
answer per maze to `/output/<id>.out`: the minimum number of 4-directional
steps from `S` to `E`, or `-1` when unreachable. When `/input` holds no file,
it reads the batch from standard input and prints the answers instead.

It uses a breadth-first search over a flat grid padded with walls, level by
level, with an index-headed list as the queue and visited cells marked as
walls in the grid itself — standard library only, no network, and fast
enough for the 0.75-second cap on the largest hidden tests.

Referral code: 38m33ybw
