# Kho lon dung cho giao dien: 14x22, 6 robot, 3 diem giao
from core.grid import FREE, SHELF

GRID = [[SHELF if r < 12 and r % 3 and c % 3 else FREE for c in range(22)] for r in range(14)]
_POS = [(1, 1), (1, 8), (1, 14), (1, 20), (4, 4), (4, 11), (4, 17), (7, 2),
        (7, 10), (7, 19), (10, 5), (10, 16)]
SHELVES = {f"S{i + 1:03}": {"position": p, "stock": {f"P00{i % 4 + 1}": 200}}
           for i, p in enumerate(_POS)}
ROBOTS = {f"R{i + 1}": {"start": (13, c), "capacity": 10 if i % 2 == 0 else 8}
          for i, c in enumerate([0, 3, 6, 15, 18, 21])}
DROPS = [(13, 9), (13, 11), (13, 13)]
