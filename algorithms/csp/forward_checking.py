import time

from core.scenarios import ASSIGNMENT


def forward_checking(capacity, orders):
    """Backtracking + Forward Checking (TV2). Gan moi don cho 1 robot, khong vuot tai trong."""
    t0 = time.perf_counter()
    nodes = 0
    names = list(orders)
    remaining = dict(capacity)
    assignment = {}
    init_domains = {
        order: [r for r, cap in capacity.items() if orders[order] <= cap]
        for order in names
    }

    def prune(domains, start_idx):
        """Tia cac robot khong du tai trong khoi mien gia tri cua cac don chua gan."""
        next_domains = {}
        for idx in range(start_idx, len(names)):
            var = names[idx]
            valid = [r for r in domains[var] if orders[var] <= remaining[r]]
            if not valid:
                return None
            next_domains[var] = valid
        return next_domains

    def solve(i, domains):
        nonlocal nodes
        nodes += 1
        if i == len(names):
            return True
        order = names[i]
        for robot in domains[order]:
            if orders[order] <= remaining[robot]:
                assignment[order] = robot
                remaining[robot] -= orders[order]
                pruned = prune(domains, i + 1)
                if pruned is not None and solve(i + 1, pruned):
                    return True
                remaining[robot] += orders[order]
                del assignment[order]
        return False

    ok = all(init_domains.values()) and solve(0, init_domains)
    by_robot = {r: [o for o in names if assignment.get(o) == r] for r in capacity}
    return {
        "success": ok,
        "assignments": by_robot if ok else {},
        "nodes_explored": nodes,
        "execution_time": time.perf_counter() - t0,
    }


if __name__ == "__main__":
    print(forward_checking(ASSIGNMENT["capacity"], ASSIGNMENT["orders"]))
