from collections import deque

from core.grid import GRID, neighbors, build_path
from core.scenarios import PATHFINDING


def bfs(grid, start, goal):
    """Tra ve (duong_di, so_o_da_duyet). duong_di = None neu khong co duong."""
    queue = deque([start])
    parent = {start: None}
    explored = 0
    while queue:
        cur = queue.popleft()
        explored += 1
        if cur == goal:
            return build_path(parent, goal), explored
        for nxt in neighbors(grid, cur):
            if nxt not in parent:
                parent[nxt] = cur
                queue.append(nxt)
    return None, explored


if __name__ == "__main__":
    path, explored = bfs(GRID, PATHFINDING["start"], PATHFINDING["goal"])
    print("Duong di:", path)
    print("So o da duyet:", explored)
