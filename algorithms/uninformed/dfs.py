import time

from core.grid import GRID, build_path, neighbors
from core.result import path_result
from core.scenarios import PATHFINDING


def dfs(grid, start, goal):
    """Depth-First Search (TV2). Tra ve dict theo mau trong core/result.py."""
    t0 = time.perf_counter()
    stack = [start]
    parent = {start: None}
    explored_set = set()
    explored = 0

    while stack:
        cur = stack.pop()
        if cur in explored_set:
            continue
        explored_set.add(cur)
        explored += 1
        if cur == goal:
            return path_result(build_path(parent, goal), explored, t0)
        for nxt in reversed(list(neighbors(grid, cur))):
            if nxt not in explored_set and nxt not in parent:
                parent[nxt] = cur
                stack.append(nxt)

    return path_result(None, explored, t0)


if __name__ == "__main__":
    print(dfs(GRID, PATHFINDING["start"], PATHFINDING["goal"]))
