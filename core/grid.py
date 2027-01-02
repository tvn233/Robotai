# Ban do chung: 0 = loi di, 1 = ke hang, 2 = vat can. Vi tri = (hang, cot)
FREE, SHELF, OBSTACLE = 0, 1, 2

GRID = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 1, 0, 1, 1, 0, 1, 1, 0],
    [0, 1, 1, 0, 1, 1, 0, 1, 1, 0],
    [0, 0, 0, 0, 2, 0, 0, 0, 0, 0],
    [0, 1, 1, 0, 1, 1, 0, 1, 1, 0],
    [0, 1, 1, 0, 1, 1, 0, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 2, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
]


def neighbors(grid, pos):
    """Cac o ke ben ma robot di duoc (len, xuong, trai, phai)."""
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        r, c = pos[0] + dr, pos[1] + dc
        if 0 <= r < len(grid) and 0 <= c < len(grid[0]) and grid[r][c] == 0:
            yield (r, c)


def pickup_cell(grid, shelf):
    """O loi di ke ben ke hang, noi robot dung de lay hang."""
    return next(neighbors(grid, shelf))


def pickup_cells(grid, shelf):
    """Moi o loi di ke ben ke hang, robot dung o nao cung lay duoc."""
    return list(neighbors(grid, shelf))


def build_path(parent, goal):
    path = []
    while goal is not None:
        path.append(goal)
        goal = parent[goal]
    return path[::-1]
