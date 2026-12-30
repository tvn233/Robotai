# Phan cong: dung Backtracking (CSP) va Hill Climbing (thu tu lay hang)
from algorithms.csp.backtracking import backtracking
from algorithms.local_search.hill_climbing import hill_climbing
from algorithms.uninformed.bfs import bfs
from core.grid import pickup_cell


def allocate(grid, orders, inventory, robots):
    """Giao cac don dang cho cho robot dang ranh."""
    for order in orders.waiting():
        idle = robots.idle()
        if not idle:
            return
        if not inventory.can_fulfill(order["items"]):
            order["status"] = "FAILED"
            continue
        tasks = inventory.split_into_tasks(order["id"], order["items"], robots.max_capacity())
        if not tasks:
            order["status"] = "FAILED"
            continue
        cells = {t["id"]: pickup_cell(grid, inventory.shelves[t["shelf"]]["position"])
                 for t in tasks}
        # robot gan diem lay hang dau tien duoc thu truoc
        idle.sort(key=lambda r: bfs(grid, r["position"], cells[tasks[0]["id"]])["cost"])
        result = backtracking({r["id"]: r["capacity"] for r in idle},
                              {t["id"]: t["weight"] for t in tasks})
        if not result["success"]:
            if len(idle) == len(robots.robots):
                order["status"] = "FAILED"  # ca doi robot cung khong cho noi
            continue
        by_id = {t["id"]: t for t in tasks}
        order["status"] = "PROCESSING"
        order["remaining"] = len(tasks)
        for robot_id, task_ids in result["assignments"].items():
            if not task_ids:
                continue
            robot = robots.robots[robot_id]
            route = hill_climbing(grid, robot["position"],
                                  {i: cells[i] for i in task_ids})["best_route"]
            robot["assigned_tasks"] = [{**by_id[i], "cell": cells[i]} for i in route]
            for task in robot["assigned_tasks"]:
                inventory.take(task)
            robot.update(status="ASSIGNED", current_order=order["id"],
                         urgent=order["urgent"], current_path=[])
