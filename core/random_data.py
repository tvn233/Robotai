# Tao hang ngau nhien tren cac ke de thu robot
import random

from core.grid import SHELF
from core.products import PRODUCTS


def random_shelves(grid, count=12, seed=None):
    """Chon ngau nhien count ke, moi ke 1 loai san pham. Tra ve dict giong SHELVES."""
    rng = random.Random(seed)
    cells = [(r, c) for r, row in enumerate(grid) for c, v in enumerate(row) if v == SHELF]
    names = list(PRODUCTS)
    shelves = {}
    for i, cell in enumerate(sorted(rng.sample(cells, count))):
        # 4 ke dau chac chan du 4 loai hang
        product = names[i] if i < len(names) else rng.choice(names)
        shelves[f"S{i + 1:03}"] = {"position": cell, "stock": {product: rng.randint(10, 40)}}
    return shelves
