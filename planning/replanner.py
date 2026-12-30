# Dung chung: robot di tung o, gap vat can moi thi tim duong lai.
from core.grid import GRID, OBSTACLE


def move_with_replan(grid, start, goal, search, new_obstacles=None):
    """search(grid, start, goal) -> dict co khoa "path": bfs, astar, dfs, ucs...
    new_obstacles: {so_buoc_da_di: o_bi_chan}
    Tra ve (cac_o_da_di, so_lan_tim_lai, toi_duoc_dich)."""
    grid = [row[:] for row in grid]  # ban sao, khong sua ban do goc
    new_obstacles = new_obstacles or {}
    cur, walked = start, [start]
    path = search(grid, cur, goal)["path"]
    replans = 0
    while cur != goal:
        blocked = new_obstacles.get(len(walked) - 1)
        if blocked and blocked != cur:
            grid[blocked[0]][blocked[1]] = OBSTACLE
        if not path:
            return walked, replans, False
        nxt = path[path.index(cur) + 1]
        if grid[nxt[0]][nxt[1]] == OBSTACLE:
            path = search(grid, cur, goal)["path"]
            replans += 1
            continue
        cur = nxt
        walked.append(cur)
    return walked, replans, True


if __name__ == "__main__":
    from algorithms.informed.astar import astar
    from algorithms.uninformed.bfs import bfs
    from core.scenarios import PATHFINDING

    for name, search in [("BFS", bfs), ("A*", astar)]:
        walked, replans, ok = move_with_replan(
            GRID, PATHFINDING["start"], PATHFINDING["goal"], search,
            new_obstacles={2: (3, 3)})
        print(name, "| toi dich:", ok, "| tim lai:", replans)
        print("  ", walked)
