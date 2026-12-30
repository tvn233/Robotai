import time
from collections import deque

from core.result import path_result
from core.grid import GRID, neighbors, build_path
from core.scenarios import PATHFINDING


def bfs(grid, start, goal):
    """Tra ve dict theo mau trong core/result.py."""
    t0 = time.perf_counter()
    queue = deque([start])
    parent = {start: None}
    explored = 0
    while queue:
        cur = queue.popleft()
        explored += 1
        if cur == goal:
            return path_result(build_path(parent, goal), explored, t0)
        for nxt in neighbors(grid, cur):
            if nxt not in parent:
                parent[nxt] = cur
                queue.append(nxt)
    return path_result(None, explored, t0)


if __name__ == "__main__":
    print(bfs(GRID, PATHFINDING["start"], PATHFINDING["goal"]))
