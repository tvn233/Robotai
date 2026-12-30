from algorithms.bfs import bfs
from core.grid import GRID, neighbors
from core.scenarios import ADVERSARIAL


def distance(grid, a, b):
    path, _ = bfs(grid, a, b)
    return len(path) - 1 if path else 99


def moves(grid, me, other):
    return [p for p in neighbors(grid, me) if p != other] or [me]


def minimax(grid, r1, r2, item, depth, r1_turn):
    """R1 lay diem cao nhat (MAX), R2 lay diem thap nhat (MIN)."""
    if r1 == item:
        return 100 + depth, r1
    if r2 == item:
        return -100 - depth, r2
    if depth == 0:
        return distance(grid, r2, item) - distance(grid, r1, item), None
    best_score, best_move = None, None
    for m in moves(grid, r1 if r1_turn else r2, r2 if r1_turn else r1):
        a, b = (m, r2) if r1_turn else (r1, m)
        score, _ = minimax(grid, a, b, item, depth - 1, not r1_turn)
        if best_score is None or (score > best_score if r1_turn else score < best_score):
            best_score, best_move = score, m
    return best_score, best_move


def play(grid, r1, r2, item, max_depth, max_turns=30):
    r1_turn = True
    for _ in range(max_turns):
        _, move = minimax(grid, r1, r2, item, max_depth, r1_turn)
        r1, r2 = (move, r2) if r1_turn else (r1, move)
        print("R1" if r1_turn else "R2", "->", move)
        if move == item:
            return "R1" if r1_turn else "R2"
        r1_turn = not r1_turn
    return None


if __name__ == "__main__":
    print("Robot thang:", play(GRID, ADVERSARIAL["robot1"], ADVERSARIAL["robot2"],
                               ADVERSARIAL["item"], ADVERSARIAL["max_depth"]))
