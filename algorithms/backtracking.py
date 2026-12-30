from core.scenarios import ASSIGNMENT


def backtracking(capacity, orders):
    """Gan moi don cho 1 robot, khong vuot tai trong. Tra ve dict hoac None."""
    names = list(orders)
    remaining = dict(capacity)
    assignment = {}

    def solve(i):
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

    return assignment if solve(0) else None


if __name__ == "__main__":
    print(backtracking(ASSIGNMENT["capacity"], ASSIGNMENT["orders"]))
