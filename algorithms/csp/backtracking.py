import time

from core.scenarios import ASSIGNMENT


def backtracking(capacity, orders):
    """Gan moi don cho 1 robot, khong vuot tai trong."""
    t0 = time.perf_counter()
    nodes = 0
    names = list(orders)
    remaining = dict(capacity)
    assignment = {}

    def solve(i):
        nonlocal nodes
        nodes += 1
        if i == len(names):
            return True
        order = names[i]
        for robot in remaining:
            if orders[order] <= remaining[robot]:
                assignment[order] = robot
                remaining[robot] -= orders[order]
                if solve(i + 1):
                    return True
                remaining[robot] += orders[order]  # quay lui
                del assignment[order]
        return False

    ok = solve(0)
    by_robot = {r: [o for o in names if assignment.get(o) == r] for r in capacity}
    return {"success": ok, "assignments": by_robot if ok else {},
            "nodes_explored": nodes, "execution_time": time.perf_counter() - t0}


if __name__ == "__main__":
    print(backtracking(ASSIGNMENT["capacity"], ASSIGNMENT["orders"]))
