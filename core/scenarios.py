# Du lieu cho 6 tinh huong. Vi tri = (hang, cot), ban do nam trong core/grid.py
from core.grid import GRID, pickup_cell

ROBOTS = {"R1": {"start": (0, 0), "capacity": 10},
          "R2": {"start": (7, 0), "capacity": 8}}

# Nhiem vu lay hang: vi tri ke va khoi luong
ORDERS = {"A": {"shelf": (1, 1), "weight": 4},
          "B": {"shelf": (2, 8), "weight": 6},
          "C": {"shelf": (4, 4), "weight": 3},
          "D": {"shelf": (5, 2), "weight": 5}}

# 1-2. Uninformed va Informed
PATHFINDING = {"start": ROBOTS["R1"]["start"],
               "goal": pickup_cell(GRID, ORDERS["C"]["shelf"])}

# 3. Local Search
PICKING = {"start": ROBOTS["R1"]["start"],
           "items": {k: pickup_cell(GRID, o["shelf"]) for k, o in ORDERS.items()}}

# 4. CSP
ASSIGNMENT = {"capacity": {k: r["capacity"] for k, r in ROBOTS.items()},
              "orders": {k: o["weight"] for k, o in ORDERS.items()}}

# 5. Complex Environment
UNCERTAIN = {**PATHFINDING,
             "slippery": [(0, 2), (3, 2)],  # AND-OR
             "sensor_range": 1}             # Partially Observable

# 6. Adversarial
ADVERSARIAL = {"robot1": ROBOTS["R1"]["start"], "robot2": ROBOTS["R2"]["start"],
               "item": (3, 5), "max_depth": 6}
