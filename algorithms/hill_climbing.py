from itertools import combinations

from algorithms.bfs import bfs
from core.grid import GRID
from core.scenarios import PICKING


def total_distance(grid, start, order):
    """Tong so buoc khi lay hang theo thu tu order."""
    total, cur = 0, start
    for item in order:
        path, _ = bfs(grid, cur, item)
        if path is None:
            return float("inf")
        total += len(path) - 1
        cur = item
    return total


def hill_climbing(grid, start, items):
    """Doi cho 2 mon, chon cach tot nhat; dung khi khong cai thien duoc."""
    order = list(items)
    best = total_distance(grid, start, order)
    while True:
        best_neighbor = None
        for i, j in combinations(range(len(order)), 2):
            new = order[:]
            new[i], new[j] = new[j], new[i]
            d = total_distance(grid, start, new)
            if d < best:
                best, best_neighbor = d, new
        if best_neighbor is None:
            return order, best
        order = best_neighbor


if __name__ == "__main__":
    start, items = PICKING["start"], PICKING["items"]
    print("Ban dau:", items, total_distance(GRID, start, items))
    print("Sau toi uu:", *hill_climbing(GRID, start, items))
