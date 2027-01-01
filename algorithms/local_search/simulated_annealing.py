import math
import random
import time

from algorithms.uninformed.bfs import bfs
from core.grid import GRID
from core.scenarios import PICKING


def _pairwise_distances(grid, points):
    """Tinh truoc khoang cach ngan nhat giua cac diem de toi uu toc do SA."""
    dist = {}
    unique = list(dict.fromkeys(points))
    for a in unique:
        for b in unique:
            if a == b:
                dist[(a, b)] = 0
            else:
                res = bfs(grid, a, b)
                dist[(a, b)] = res["cost"] if res["success"] else float("inf")
    return dist


def simulated_annealing(
    grid,
    start,
    items,
    initial_temp=30.0,
    cooling_rate=0.95,
    min_temp=0.05,
    seed=42,
):
    """Simulated Annealing (TV2). items = {ma_don: o_lay_hang}."""
    t0 = time.perf_counter()
    rng = random.Random(seed)
    dist = _pairwise_distances(grid, [start, *items.values()])

    def route_cost(route):
        total, cur = 0, start
        for key in route:
            nxt = items[key]
            d = dist[(cur, nxt)]
            if d == float("inf"):
                return float("inf")
            total += d
            cur = nxt
        return total

    current = list(items)
    current_cost = route_cost(current)
    best, best_cost = current[:], current_cost
    temp = initial_temp
    iterations = 0

    if len(current) >= 2:
        while temp > min_temp:
            iterations += 1
            i, j = rng.sample(range(len(current)), 2)
            cand = current[:]
            cand[i], cand[j] = cand[j], cand[i]
            cand_cost = route_cost(cand)
            delta = cand_cost - current_cost
            if delta < 0 or (
                cand_cost != float("inf") and rng.random() < math.exp(-delta / temp)
            ):
                current, current_cost = cand, cand_cost
                if current_cost < best_cost:
                    best, best_cost = current[:], current_cost
            temp *= cooling_rate

    ok = best_cost != float("inf")
    return {
        "success": ok,
        "best_route": best if ok else [],
        "total_cost": best_cost if ok else None,
        "iterations": iterations,
        "execution_time": time.perf_counter() - t0,
    }


if __name__ == "__main__":
    print(simulated_annealing(GRID, PICKING["start"], PICKING["items"]))
