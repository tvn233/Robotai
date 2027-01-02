# Chay toan bo luong: nhan don -> phan cong -> lay hang -> ve diem tap ket
from core.grid import GRID
from core.products import DROP_OFF_POINT
from management.inventory_manager import InventoryManager
from management.order_manager import OrderManager
from management.robot_manager import RobotManager
from management.task_allocator import allocate
from traffic.traffic_manager import move_step


def step(grid, orders, inventory, robot_manager, drops=(DROP_OFF_POINT,)):
    """Mot don vi thoi gian cua mo phong. Giao dien co the goi ham nay roi ve lai."""
    log = []
    allocate(grid, orders, inventory, robot_manager, drops, log)
    robots, targets = robot_manager.robots, {}
    for rid, r in robots.items():
        if r["status"] == "IDLE":
            if r["position"] != r["home"]:  # bi day di thi quay ve cho dau
                targets[rid] = r["home"]
            continue
        if r["assigned_tasks"]:
            task = r["assigned_tasks"][0]
            if r["position"] == task["cell"]:  # ton 1 buoc de lay hang
                r["status"] = "PICKING"
                r["current_load"] += task["weight"]
                r.setdefault("carried", []).append(r["assigned_tasks"].pop(0))
                log.append(f"{rid} lay {task['qty']} {task['product']} tai {task['shelf']}")
                continue
            r["status"], targets[rid] = "MOVING", task["cell"]
        elif r.get("carried"):
            if r["position"] in drops:
                orders.complete_tasks(r.pop("carried"))
                log.append(f"{rid} giao hang cua {r['current_order']}")
                r.update(current_load=0, current_order=None, urgent=False, status="RETURNING")
                continue
            r["status"] = "RETURNING"
            targets[rid] = min(drops, key=lambda d: abs(d[0] - r["position"][0]) + abs(d[1] - r["position"][1]))
        elif r["position"] == r["home"]:
            r.update(status="IDLE", wait_time=0)
        else:
            targets[rid] = r["home"]  # tra diem tap ket cho robot khac
    move_step(grid, robots, targets)
    return log


def run(orders, inventory, robot_manager, max_steps=500, verbose=True):
    for t in range(1, max_steps + 1):
        for line in step(GRID, orders, inventory, robot_manager):
            if verbose:
                print(f"t={t:3} {line}")
        if orders.all_closed() and robot_manager.all_home():
            return t
    return None  # qua so buoc cho phep


if __name__ == "__main__":
    orders = OrderManager()
    orders.add("ORD001", {"P001": 3, "P003": 1})
    orders.add("ORD002", {"P002": 2, "P004": 1})
    orders.add("ORD003", {"P003": 3})
    orders.add("ORD004", {"P001": 2}, urgent=True)
    orders.add("ORD005", {"P004": 99})  # khong du hang
    total = run(orders, InventoryManager(), RobotManager())
    print("Tong so buoc:", total)
    for o in orders.orders.values():
        print(o["id"], o["status"])
