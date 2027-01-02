class OrderManager:
    """Hang doi don hang: don khan truoc, sau do den truoc lam truoc."""

    def __init__(self):
        self.orders = {}

    def add(self, order_id, items, urgent=False, shelf=None):
        if order_id in self.orders:
            raise ValueError("Trung ma don " + order_id)
        self.orders[order_id] = {"id": order_id, "items": items, "urgent": urgent,
                                 "status": "WAITING", "remaining": 0, "shelf": shelf}

    def waiting(self):
        queue = [o for o in self.orders.values() if o["status"] == "WAITING"]
        return sorted(queue, key=lambda o: not o["urgent"])

    def complete_tasks(self, tasks):
        for task in tasks:
            order = self.orders[task["order"]]
            order["remaining"] -= 1
            if order["remaining"] == 0:
                order["status"] = "DONE"

    def all_closed(self):
        return all(o["status"] in ("DONE", "FAILED") for o in self.orders.values())
