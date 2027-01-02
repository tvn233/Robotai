from core.scenarios import ROBOTS


class RobotManager:
    def __init__(self, robots=ROBOTS):
        self.robots = {
            rid: {"id": rid, "home": r["start"], "position": r["start"],
                  "capacity": r["capacity"], "current_load": 0, "status": "IDLE",
                  "current_order": None, "assigned_tasks": [], "current_path": [],
                  "wait_time": 0, "urgent": False}
            for rid, r in robots.items()}

    def idle(self):
        return [r for r in self.robots.values() if r["status"] == "IDLE"]

    def all_home(self):
        return all(r["status"] == "IDLE" and r["position"] == r["home"] for r in self.robots.values())

    def max_capacity(self):
        return max(r["capacity"] for r in self.robots.values())
