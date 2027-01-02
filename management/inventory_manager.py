import copy

from core.products import PRODUCTS, SHELVES


class InventoryManager:
    def __init__(self, products=PRODUCTS, shelves=SHELVES):
        self.products = products
        self.shelves = copy.deepcopy(shelves)  # khong sua du lieu goc

    def total_stock(self, product):
        return sum(s["stock"].get(product, 0) for s in self.shelves.values())

    def can_fulfill(self, items):
        return all(p in self.products and q > 0 and self.total_stock(p) >= q
                   for p, q in items.items())

    def split_into_tasks(self, order_id, items, max_load, only_shelf=None):
        """Chia don thanh cac task (ke, san pham, so luong), moi task vua 1 robot."""
        tasks = []
        for product, need in items.items():
            weight = self.products[product]["weight"]
            per_task = max_load // weight
            if per_task == 0:
                return None  # 1 san pham nang hon suc tai
            for shelf_id, shelf in self.shelves.items():
                if only_shelf and shelf_id not in only_shelf:
                    continue
                have = min(need, shelf["stock"].get(product, 0))
                while have > 0:
                    qty = min(have, per_task)
                    tasks.append({"id": f"{order_id}-T{len(tasks) + 1}", "order": order_id,
                                  "shelf": shelf_id, "product": product,
                                  "qty": qty, "weight": qty * weight})
                    have -= qty
                    need -= qty
        return tasks

    def take(self, task):
        """Tru ton kho (giu hang cho task ngay khi phan cong)."""
        self.shelves[task["shelf"]]["stock"][task["product"]] -= task["qty"]
