import time
from itertools import combinations

from algorithms.uninformed.bfs import bfs
from core.grid import GRID
from core.scenarios import PICKING


def best_cells(grid, start, options, ends=()):
    """options = danh sach cac o co the dung cua tung ke, theo thu tu ghe.
    Tra ve (tong_so_buoc, cac_o_chon). ends: cac diem giao de tinh luot ve."""
    def dist(a, b):
        found = bfs(grid, a, b)
        return found["cost"] if found["success"] else float("inf")

    paths = {start: (0, [])}  # o dang dung -> (chi phi tot nhat, cac o da chon)
    for cells in options:
        if isinstance(cells, tuple):  # chi co 1 o co dinh
            cells = [cells]
        paths = {c: min((cost + dist(p, c), chosen + [c]) for p, (cost, chosen) in paths.items())
                 for c in cells}
    return min((cost + min((dist(p, e) for e in ends), default=0), chosen)
               for p, (cost, chosen) in paths.items())


def hill_climbing(grid, start, items, ends=()):
    """items = {ma_don: o_lay_hang hoac [cac_o]}. Doi cho 2 mon, giu cach tot nhat."""
    t0 = time.perf_counter()

    def cost(route):
        return best_cells(grid, start, [items[i] for i in route], ends)[0]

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
            cells = best_cells(grid, start, [items[i] for i in route], ends)[1] if ok else []
            return {"success": ok, "best_route": route if ok else [], "cells": cells,
                    "total_cost": best if ok else None, "iterations": iterations,
                    "execution_time": time.perf_counter() - t0}
        route = best_neighbor


if __name__ == "__main__":
    print(hill_climbing(GRID, PICKING["start"], PICKING["items"]))
