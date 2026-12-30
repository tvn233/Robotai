# Dieu phoi theo PIBT: robot uu tien cao di truoc va day robot dang chan duong
from algorithms.uninformed.bfs import bfs
from core.grid import neighbors
from traffic.reservation_table import ReservationTable


def priority(robot):
    """Cho qua lau (aging) > dang mang hang > don khan > cho lau hon > ID."""
    return (robot["wait_time"] < 40, robot["current_load"] == 0, not robot["urgent"],
            -robot["wait_time"], robot["id"])


def move_step(grid, robots, targets):
    """Moi robot di toi da 1 o. targets = {id: o_dich}; robot khac co the bi day."""
    table = ReservationTable({rid: r["position"] for rid, r in robots.items()})

    def distance(cell, target):
        return bfs(grid, cell, target)["cost"]

    def plan(rid):
        here = table.now[rid]
        target = targets.get(rid, here)  # khong co viec: muon dung yen
        options = [here] + list(neighbors(grid, here))
        options.sort(key=lambda c: (distance(c, target), c in table.at))
        for cell in options:
            if not table.can_reserve(rid, cell):
                continue
            table.next[rid] = cell
            other = table.at.get(cell)
            if other and other != rid and other not in table.next and not plan(other):
                continue  # robot dang chan khong ne duoc, thu o khac
            return True
        table.next[rid] = here
        return False

    for rid in sorted(targets, key=lambda i: priority(robots[i])):
        if rid not in table.next:
            plan(rid)

    for rid, robot in robots.items():
        robot["position"] = table.next.get(rid, robot["position"])
        arrived = rid not in targets or robot["position"] == targets[rid]
        robot["wait_time"] = 0 if arrived else robot["wait_time"] + 1
