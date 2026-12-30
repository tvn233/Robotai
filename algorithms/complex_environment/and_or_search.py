import time

from core.grid import GRID, neighbors
from core.scenarios import UNCERTAIN

ACTIONS = {"len": (-1, 0), "xuong": (1, 0), "trai": (0, -1), "phai": (0, 1)}


def results(grid, state, move, slippery):
    """Cac vi tri co the xay ra sau 1 hanh dong."""
    dr, dc = move
    nxt = (state[0] + dr, state[1] + dc)
    if nxt not in neighbors(grid, state):
        return []
    outcomes = [nxt]
    if nxt in slippery:
        slide = (nxt[0] + dr, nxt[1] + dc)
        if slide in neighbors(grid, nxt):
            outcomes.append(slide)
    return outcomes


def or_search(grid, state, goal, slippery, path, limit, count):
    count[0] += 1
    if state == goal:
        return "DICH"
    if state in path or limit == 0:
        return None
    for name, move in ACTIONS.items():
        outcomes = results(grid, state, move, slippery)
        if not outcomes:
            continue
        plan = and_search(grid, outcomes, goal, slippery, path | {state}, limit - 1, count)
        if plan is not None:
            return (name, plan)
    return None


def and_search(grid, states, goal, slippery, path, limit, count):
    """Moi ket qua co the xay ra deu phai co ke hoach."""
    plans = {}
    for s in states:
        plan = or_search(grid, s, goal, slippery, path, limit, count)
        if plan is None:
            return None
        plans[s] = plan
    return plans


def and_or_search(grid, start, goal, slippery, max_depth=20):
    t0, count, plan = time.perf_counter(), [0], None
    for limit in range(max_depth + 1):  # tang dan do sau de ke hoach ngan
        plan = or_search(grid, start, goal, set(slippery), frozenset(), limit, count)
        if plan is not None:
            break
    return {"success": plan is not None, "plan": plan, "nodes_explored": count[0],
            "execution_time": time.perf_counter() - t0}


def print_plan(plan, indent=0):
    if plan == "DICH":
        print(" " * indent + "Toi dich")
        return
    action, branches = plan
    print(" " * indent + "Di " + action)
    for state, sub in branches.items():
        if len(branches) > 1:
            print(" " * indent + f"Neu dang o {state}:")
            print_plan(sub, indent + 4)
        else:
            print_plan(sub, indent)


if __name__ == "__main__":
    result = and_or_search(GRID, UNCERTAIN["start"], UNCERTAIN["goal"], UNCERTAIN["slippery"])
    if result["success"]:
        print_plan(result["plan"])
    else:
        print("Khong co ke hoach")
    print("So node:", result["nodes_explored"])
