import heapq
import time

from core.result import path_result
from core.grid import GRID, neighbors, build_path
from core.scenarios import PATHFINDING


def heuristic(a, b):
    """Khoang cach Manhattan."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grid, start, goal):
    """Tra ve dict theo mau trong core/result.py."""
    t0 = time.perf_counter()
    heap = [(heuristic(start, goal), 0, start)]  # (f, g, o)
    parent = {start: None}
    cost = {start: 0}
    explored = 0
    while heap:
        _, g, cur = heapq.heappop(heap)
        if g > cost[cur]:
            continue  # ban ghi cu, bo qua
        explored += 1
        if cur == goal:
            return path_result(build_path(parent, goal), explored, t0)
        for nxt in neighbors(grid, cur):
            if g + 1 < cost.get(nxt, float("inf")):
                cost[nxt] = g + 1
                parent[nxt] = cur
                heapq.heappush(heap, (g + 1 + heuristic(nxt, goal), g + 1, nxt))
    return path_result(None, explored, t0)


if __name__ == "__main__":
    print(astar(GRID, PATHFINDING["start"], PATHFINDING["goal"]))
