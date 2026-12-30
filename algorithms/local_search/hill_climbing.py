import time
from itertools import combinations

from algorithms.uninformed.bfs import bfs
from core.grid import GRID
from core.scenarios import PICKING


def total_distance(grid, start, order):
    """Tong so buoc khi lay hang theo thu tu order."""
    total, cur = 0, start
    for item in order:
        found = bfs(grid, cur, item)
        if not found["success"]:
            return float("inf")
        total += found["cost"]
        cur = item
    return total


def hill_climbing(grid, start, items):
    """items = {ma_don: o_lay_hang}. Doi cho 2 mon, giu cach tot nhat."""
    t0 = time.perf_counter()

    def cost(route):
        return total_distance(grid, start, [items[i] for i in route])

    route = list(items)
    best, iterations = cost(route), 0
    while True:
        iterations += 1
        best_neighbor = None
        for i, j in combinations(range(len(route)), 2):
            new = route[:]
            new[i], new[j] = new[j], new[i]
            d = cost(new)
            if d < best:
                best, best_neighbor = d, new
        if best_neighbor is None:
            ok = best != float("inf")
            return {"success": ok, "best_route": route if ok else [],
                    "total_cost": best if ok else None, "iterations": iterations,
                    "execution_time": time.perf_counter() - t0}
        route = best_neighbor


if __name__ == "__main__":
    print(hill_climbing(GRID, PICKING["start"], PICKING["items"]))
