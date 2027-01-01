import time

from algorithms.uninformed.bfs import bfs
from core.grid import GRID, neighbors
from core.scenarios import ADVERSARIAL


def distance(grid, a, b):
    found = bfs(grid, a, b)
    return found["cost"] if found["success"] else 99


def moves(grid, me, other):
    return [p for p in neighbors(grid, me) if p != other] or [me]


def alpha_beta(grid, r1, r2, item, depth, alpha, beta, r1_turn, count, pruned):
    """Alpha-Beta Pruning (TV2). R1 la MAX, R2 la MIN."""
    count[0] += 1
    if r1 == item:
        return 100 + depth, r1
    if r2 == item:
        return -100 - depth, r2
    if depth == 0:
        return distance(grid, r2, item) - distance(grid, r1, item), None

    options = moves(grid, r1 if r1_turn else r2, r2 if r1_turn else r1)
    best_move = options[0]

    if r1_turn:
        best_score = float("-inf")
        for idx, m in enumerate(options):
            score, _ = alpha_beta(grid, m, r2, item, depth - 1, alpha, beta, False, count, pruned)
            if score > best_score:
                best_score, best_move = score, m
            alpha = max(alpha, best_score)
            if alpha >= beta:
                pruned[0] += len(options) - idx - 1
                break
        return best_score, best_move

    best_score = float("inf")
    for idx, m in enumerate(options):
        score, _ = alpha_beta(grid, r1, m, item, depth - 1, alpha, beta, True, count, pruned)
        if score < best_score:
            best_score, best_move = score, m
        beta = min(beta, best_score)
        if alpha >= beta:
            pruned[0] += len(options) - idx - 1
            break
    return best_score, best_move


def choose_move(grid, r1, r2, item, max_depth, r1_turn=True):
    """Chon 1 buoc di bang Alpha-Beta Pruning, tra ve dict ket qua chuan."""
    t0, count, pruned = time.perf_counter(), [0], [0]
    value, move = alpha_beta(
        grid, r1, r2, item, max_depth, float("-inf"), float("inf"), r1_turn, count, pruned
    )
    me = r1 if r1_turn else r2
    names = {
        (-1, 0): "MOVE_UP",
        (1, 0): "MOVE_DOWN",
        (0, -1): "MOVE_LEFT",
        (0, 1): "MOVE_RIGHT",
        (0, 0): "WAIT",
    }
    action = names.get((move[0] - me[0], move[1] - me[1])) if move else None
    return {
        "success": move is not None,
        "action": action,
        "position": move,
        "value": value,
        "nodes_explored": count[0],
        "pruned_branches": pruned[0],
        "execution_time": time.perf_counter() - t0,
    }


def play(grid, r1, r2, item, max_depth, max_turns=30):
    r1_turn = True
    for _ in range(max_turns):
        move = choose_move(grid, r1, r2, item, max_depth, r1_turn)["position"]
        r1, r2 = (move, r2) if r1_turn else (r1, move)
        print("R1" if r1_turn else "R2", "->", move)
        if move == item:
            return "R1" if r1_turn else "R2"
        r1_turn = not r1_turn
    return None


if __name__ == "__main__":
    print(
        "Robot thang:",
        play(
            GRID,
            ADVERSARIAL["robot1"],
            ADVERSARIAL["robot2"],
            ADVERSARIAL["item"],
            ADVERSARIAL["max_depth"],
        ),
    )
