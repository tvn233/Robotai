import heapq
import time

from core.grid import FREE, GRID
from core.scenarios import UNCERTAIN

ACTIONS = {"len": (-1, 0), "xuong": (1, 0), "trai": (0, -1), "phai": (0, 1)}


def _move_or_stay(grid, pos, move):
    r, c = pos[0] + move[0], pos[1] + move[1]
    if 0 <= r < len(grid) and 0 <= c < len(grid[0]) and grid[r][c] == FREE:
        return (r, c)
    return pos


def _belief_step(grid, belief, move):
    return frozenset(_move_or_stay(grid, pos, move) for pos in belief)


def _heuristic(belief, goal):
    """Heuristic chap nhan duoc: khoang cach Manhattan lon nhat tu tap niem tin toi dich."""
    return max(abs(p[0] - goal[0]) + abs(p[1] - goal[1]) for p in belief)


def sensorless_search(grid, initial_belief, goal, max_nodes=25000):
    """Sensorless (Conformant) Search (TV2) trong khong gian trang thai niem tin."""
    t0 = time.perf_counter()
    start_belief = frozenset(initial_belief)
    goal_belief = frozenset({goal})

    heap = [(_heuristic(start_belief, goal), 0, 0, start_belief)]
    parent = {start_belief: (None, None)}
    best_g = {start_belief: 0}
    explored = 0
    counter = 1

    while heap and explored < max_nodes:
        _, g, _, belief = heapq.heappop(heap)
        if g > best_g.get(belief, float("inf")):
            continue
        explored += 1
        if belief == goal_belief:
            plan = []
            cur = belief
            while cur is not None:
                prev, act = parent[cur]
                if act is not None:
                    plan.append(act)
                cur = prev
            plan.reverse()
            return {
                "success": True,
                "plan": plan,
                "nodes_explored": explored,
                "execution_time": time.perf_counter() - t0,
            }

        for name, move in ACTIONS.items():
            nxt = _belief_step(grid, belief, move)
            new_g = g + 1
            if new_g < best_g.get(nxt, float("inf")):
                best_g[nxt] = new_g
                parent[nxt] = (belief, name)
                heapq.heappush(heap, (new_g + _heuristic(nxt, goal), new_g, counter, nxt))
                counter += 1

    return {
        "success": False,
        "plan": None,
        "nodes_explored": explored,
        "execution_time": time.perf_counter() - t0,
    }


if __name__ == "__main__":
    belief = [UNCERTAIN["start"], (0, 3), (3, 0)]
    print(sensorless_search(GRID, belief, UNCERTAIN["goal"]))
