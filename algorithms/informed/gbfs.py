import heapq
import time

from core.grid import GRID, build_path, neighbors
from core.result import path_result
from core.scenarios import PATHFINDING


def heuristic(a, b):
    """Khoang cach Manhattan."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def gbfs(grid, start, goal):
    """Greedy Best-First Search (TV2). Tra ve dict theo mau trong core/result.py."""
    t0 = time.perf_counter()
    heap = [(heuristic(start, goal), start)]
    parent = {start: None}
    explored_set = set()
    explored = 0

    while heap:
        _, cur = heapq.heappop(heap)
        if cur in explored_set:
            continue
        explored_set.add(cur)
        explored += 1
        if cur == goal:
            return path_result(build_path(parent, goal), explored, t0)
        for nxt in neighbors(grid, cur):
            if nxt not in explored_set and nxt not in parent:
                parent[nxt] = cur
                heapq.heappush(heap, (heuristic(nxt, goal), nxt))

    return path_result(None, explored, t0)


if __name__ == "__main__":
    print(gbfs(GRID, PATHFINDING["start"], PATHFINDING["goal"]))
