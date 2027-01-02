# Giao dien mo phong kho. Chay: python -m interface.gui
import random
import tkinter as tk
from tkinter import ttk

from algorithms.adversarial.alpha_beta import choose_move as alpha_beta_move
from algorithms.adversarial.minimax import choose_move
from algorithms.complex_environment.and_or_search import and_or_search
from algorithms.complex_environment.sensorless_search import sensorless_search
from algorithms.csp.backtracking import backtracking
from algorithms.csp.forward_checking import forward_checking
from algorithms.informed.astar import astar
from algorithms.informed.gbfs import gbfs
from algorithms.local_search.hill_climbing import hill_climbing
from algorithms.local_search.simulated_annealing import simulated_annealing
from algorithms.uninformed.bfs import bfs
from algorithms.uninformed.dfs import dfs
from core.big_map import DROPS, GRID, ROBOTS, SHELVES
from core.grid import FREE, OBSTACLE, SHELF, neighbors, pickup_cell
from core.grid import GRID as SMALL
from core.products import PRODUCTS
from core.random_data import random_shelves
from core.scenarios import ADVERSARIAL, ASSIGNMENT, UNCERTAIN
from main import step
from management.inventory_manager import InventoryManager
from management.order_manager import OrderManager
from management.robot_manager import RobotManager

CELL, FRAMES = 44, 8
BG, PANEL = "#0f172a", "#1e293b"
COLORS = ["#3b82f6", "#f97316", "#22c55e", "#a855f7", "#ec4899", "#14b8a6"]
START, GOAL = (13, 0), pickup_cell(GRID, (1, 14))
ITEMS = {sid: pickup_cell(GRID, SHELVES[sid]["position"]) for sid in ("S004", "S001", "S010", "S005")}
# Them thuat toan moi: them 1 dong. Tim duong thi ham nhan (grid, start, goal)
PATH_ALGOS = {"BFS": bfs, "DFS": dfs, "A*": astar, "GBFS": gbfs}
SENSORLESS_BELIEF = [UNCERTAIN["start"], (0, 3), (3, 0)]
OTHER_ALGOS = {
    "Hill Climbing": lambda g: hill_climbing(g, START, ITEMS),
    "Simulated Annealing": lambda g: simulated_annealing(g, START, ITEMS),
    "Backtracking": lambda g: backtracking(ASSIGNMENT["capacity"], ASSIGNMENT["orders"]),
    "Forward Checking": lambda g: forward_checking(ASSIGNMENT["capacity"], ASSIGNMENT["orders"]),
    "AND-OR": lambda g: and_or_search(SMALL, UNCERTAIN["start"], UNCERTAIN["goal"],
                                      UNCERTAIN["slippery"]),
    "Sensorless": lambda g: sensorless_search(SMALL, SENSORLESS_BELIEF, UNCERTAIN["goal"]),
    "Minimax": lambda g: choose_move(SMALL, ADVERSARIAL["robot1"], ADVERSARIAL["robot2"],
                                     ADVERSARIAL["item"], ADVERSARIAL["max_depth"]),
    "Alpha-Beta": lambda g: alpha_beta_move(SMALL, ADVERSARIAL["robot1"], ADVERSARIAL["robot2"],
                                            ADVERSARIAL["item"], ADVERSARIAL["max_depth"]),
}


class App:
    def __init__(self, root):
        self.root = root
        root.title("Robot dieu phoi hang trong kho")
        root.configure(bg=BG)
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TButton", padding=6, font=("Segoe UI", 10))
        style.configure("Treeview", background=PANEL, fieldbackground=PANEL, foreground="white",
                        rowheight=22)
        self.canvas = tk.Canvas(root, width=CELL * len(GRID[0]), height=CELL * len(GRID),
                                bg=BG, highlightthickness=0)
        self.canvas.grid(row=0, column=0, padx=10, pady=10, sticky="n")
        self.canvas.bind("<Button-1>", self.click)
        self.canvas.bind("<Motion>", self.hover)
        side = tk.Frame(root, bg=BG)
        side.grid(row=0, column=1, sticky="n", padx=(0, 10), pady=10)
        for i, (text, cmd) in enumerate([("Chay / Dung", self.toggle), ("1 buoc", self.tick),
                                         ("Them don", self.add_order), ("Lam lai", self.reset)]):
            ttk.Button(side, text=text, command=cmd, width=11).grid(row=0, column=i, padx=2)
        self.algo = ttk.Combobox(side, values=[*PATH_ALGOS, *OTHER_ALGOS], state="readonly")
        self.algo.set("A*")
        self.algo.grid(row=1, column=0, columnspan=2, pady=8, sticky="ew")
        ttk.Button(side, text="Chay thuat toan", command=self.demo).grid(
            row=1, column=2, columnspan=2, sticky="ew")
        self.robot_table = self.table(side, 2, ("Robot", "Trang thai", "Don", "Tai"), 6)
        self.order_table = self.table(side, 3, ("Don", "Trang thai", "Uu tien", "San pham"), 7)
        self.log = tk.Text(side, width=56, height=9, wrap="word", bg=PANEL, fg="#e2e8f0",
                           relief="flat", font=("Consolas", 9))
        self.log.grid(row=4, column=0, columnspan=4, sticky="ew")
        ttk.Button(side, text="Hang ngau nhien", command=self.new_goods).grid(
            row=5, column=0, columnspan=4, sticky="ew", pady=(8, 0))
        manual = tk.Frame(side, bg=BG)
        manual.grid(row=6, column=0, columnspan=4, sticky="ew", pady=(6, 0))
        ttk.Button(manual, text="Xoa het don", command=self.clear_orders).pack(side="left")
        tk.Label(manual, text=" So luong:", bg=BG, fg="white").pack(side="left")
        self.qty = ttk.Spinbox(manual, from_=1, to=10, width=4)
        self.qty.set(1)
        self.qty.pack(side="left")
        self.where = tk.Label(manual, bg=BG, fg="#facc15", font=("Consolas", 10, "bold"))
        self.where.pack(side="left", padx=10)
        self.running, self.shelves = False, SHELVES
        self.reset()
        self.loop()

    def table(self, parent, row, columns, height):
        t = ttk.Treeview(parent, columns=columns, show="headings", height=height)
        for c in columns:
            t.heading(c, text=c)
            t.column(c, width=98, anchor="center")
        t.grid(row=row, column=0, columnspan=4, pady=(0, 8), sticky="ew")
        return t

    def new_goods(self):
        self.shelves = random_shelves(GRID)
        self.reset()
        for sid, s in self.shelves.items():
            self.write(f"{sid} {s['position']}: {s['stock']}")

    def reset(self):
        self.manual = False
        self.running, self.time, self.path, self.frame = False, 0, [], 0
        self.grid = [row[:] for row in GRID]
        self.orders = OrderManager()
        self.inventory = InventoryManager(shelves=self.shelves)
        self.robots = RobotManager(ROBOTS)
        self.previous = {}
        self.log.delete("1.0", "end")
        for _ in range(5):
            self.add_order()

    def write(self, text):
        self.log.insert("end", text + "\n")
        self.log.see("end")

    def pending_shelves(self):
        """Cac ke dang cho robot toi lay."""
        pending = {t["shelf"] for x in self.robots.robots.values() for t in x["assigned_tasks"]}
        for o in self.orders.waiting():
            pending |= set(o["shelf"] or ())
        return pending

    def add_order(self):
        """Don ngau nhien: toi da 2 ke chua co ai lay, moi ke 1 loai hang."""
        busy, items, chosen = self.pending_shelves(), {}, []
        free = [(k, v) for k, v in self.inventory.shelves.items() if k not in busy]
        for sid, shelf in random.sample(free, len(free)):
            product = next((p for p, q in shelf["stock"].items() if q >= 2 and p not in items), None)
            if product:
                items[product] = random.randint(1, 2)
                chosen.append(sid)
            if len(chosen) == 2:
                break
        if not chosen:
            return self.write("Ke nao cung dang co robot lay, doi mot chut")
        oid = f"ORD{len(self.orders.orders) + 1:03}"
        self.orders.add(oid, items, urgent=random.random() < 0.2, shelf=chosen)
        self.write(f"{oid}: {items} tai {', '.join(chosen)}")
        self.draw()

    def toggle(self):
        self.running = not self.running

    def tick(self):
        if self.orders.all_closed() and self.robots.all_home():
            self.running = False
            return
        self.time, self.path = self.time + 1, []
        self.previous = {k: v["position"] for k, v in self.robots.robots.items()}
        for line in step(self.grid, self.orders, self.inventory, self.robots, DROPS):
            self.write(f"t={self.time} {line}")
        self.frame = 0
        self.draw()

    def loop(self):
        if self.frame < FRAMES:
            self.frame += 1
            self.draw_robots()
        elif self.running:
            self.tick()
        self.root.after(45, self.loop)

    def hover(self, event):
        self.where.config(text=f"(hang {event.y // CELL}, cot {event.x // CELL})")

    def click(self, event):
        cell = (event.y // CELL, event.x // CELL)
        if 0 <= cell[0] < len(GRID) and 0 <= cell[1] < len(GRID[0]) and GRID[cell[0]][cell[1]] == SHELF:
            self.order_at(cell)
        else:
            self.toggle_obstacle(event)

    def order_at(self, cell):
        """Dat don lay hang tai dung ke vua bam; he thong chon robot gan nhat."""
        shelves, qty = self.inventory.shelves, int(self.qty.get())
        sid = next((k for k, v in shelves.items() if v["position"] == cell), None)
        if sid is None:  # ke chua co hang
            sid = f"S{len(shelves) + 1:03}"
            shelves[sid] = {"position": cell, "stock": {}}
        stock = shelves[sid]["stock"]
        product = next((p for p, q in stock.items() if q > 0), None) or random.choice(list(PRODUCTS))
        # che do tu dat: dat dung so hang can lay, lay xong la ke trong
        if self.manual or stock.get(product, 0) < qty:
            stock[product] = stock.get(product, 0) + qty
        oid = f"ORD{len(self.orders.orders) + 1:03}"
        self.orders.add(oid, {product: qty}, urgent=True, shelf=[sid])
        self.write(f"{oid}: {qty} {product} tai {sid}, ke o hang {cell[0]} cot {cell[1]}")
        self.running = True
        self.draw()

    def clear_orders(self):
        self.reset()
        self.manual = True
        self.inventory.shelves.clear()  # kho trong, chi co hang ban dat
        self.orders = OrderManager()
        self.log.delete("1.0", "end")
        self.write("Bam vao mot ke de dat don")
        self.draw()

    def toggle_obstacle(self, event):
        cell = (event.y // CELL, event.x // CELL)
        r, c = cell
        if not (0 <= r < len(GRID) and 0 <= c < len(GRID[0])) or GRID[r][c] == SHELF:
            return
        keep = {*DROPS, *(pickup_cell(GRID, s["position"]) for s in self.inventory.shelves.values())}
        keep |= {t["cell"] for x in self.robots.robots.values() for t in x["assigned_tasks"]}
        keep |= {p for x in self.robots.robots.values() for p in (x["position"], x["home"])}
        if cell in keep:
            return self.write("Khong dat vat can o day")
        old = self.grid[r][c]
        self.grid[r][c] = FREE if old == OBSTACLE else OBSTACLE
        free = [(i, j) for i, row in enumerate(self.grid) for j, v in enumerate(row) if v == FREE]
        seen, todo = {free[0]}, [free[0]]
        while todo:
            for n in neighbors(self.grid, todo.pop()):
                if n not in seen:
                    seen.add(n)
                    todo.append(n)
        if len(seen) < len(free):  # khong cho chia cat kho
            self.grid[r][c] = old
            self.write("Vat can nay chan mat loi di")
        self.path = []
        self.draw()

    def demo(self):
        self.running = False
        name = self.algo.get()
        if name in PATH_ALGOS:
            res = PATH_ALGOS[name](self.grid, START, GOAL)
            self.path = res["path"]
            res = {k: v for k, v in res.items() if k != "path"}
        else:
            try:
                res = OTHER_ALGOS[name](self.grid)
            except StopIteration:
                res = "Khong chay duoc voi vat can hien tai"
        small = (
            " (tren ban do nho 8x10)"
            if name in ("AND-OR", "Sensorless", "Minimax", "Alpha-Beta")
            else ""
        )
        self.write(f"--- {name}{small}: {res}")
        self.draw()

    def box(self, cell, pad, shape="rectangle", **kw):
        r, c = cell
        draw = getattr(self.canvas, "create_" + shape)
        draw(c * CELL + pad, r * CELL + pad, (c + 1) * CELL - pad, (r + 1) * CELL - pad, **kw)

    def text(self, cell, text, color="white", **kw):
        self.canvas.create_text((cell[1] + .5) * CELL, (cell[0] + .5) * CELL,
                                text=text, fill=color, font=("Segoe UI", 8, "bold"), **kw)

    def draw(self):
        self.canvas.delete("all")
        for r, row in enumerate(self.grid):
            for c, v in enumerate(row):
                self.box((r, c), 1, fill=PANEL, outline="")
                if v == SHELF:
                    self.box((r, c), 3, fill="#92633a", outline="#c08a55", width=2)
                elif v == OBSTACLE:
                    self.box((r, c), 4, fill="#dc2626", outline="")
                    self.text((r, c), "X")
        pending = self.pending_shelves()  # chi sang ke dang cho lay
        for sid, s in self.inventory.shelves.items():
            if sid not in pending:
                continue
            self.box(s["position"], 3, fill="#d97706", outline="#fde68a", width=2)
            self.text(s["position"], sid)
        for cell in DROPS:
            self.box(cell, 3, fill="#15803d", outline="#86efac", width=2)
            self.text(cell, "GIAO")
        for i, x in enumerate(self.robots.robots.values()):
            self.box(x["home"], 4, outline=COLORS[i], width=2, dash=(3, 2))
        for cell in self.path:
            self.box(cell, 16, "oval", fill="#facc15", outline="")
        for i, x in enumerate(self.robots.robots.values()):
            if x["assigned_tasks"]:
                self.box(x["assigned_tasks"][0]["cell"], 12, "oval", outline=COLORS[i], width=3)
        self.draw_robots()
        self.robot_table.delete(*self.robot_table.get_children())
        for i, (rid, x) in enumerate(self.robots.robots.items()):
            self.robot_table.insert("", "end", tags=(rid,), values=(
                rid, x["status"], x["current_order"] or "-", f"{x['current_load']}/{x['capacity']}"))
            self.robot_table.tag_configure(rid, foreground=COLORS[i])
        self.order_table.delete(*self.order_table.get_children())
        ordered = sorted(self.orders.orders.values(), key=lambda o: o["status"] in ("DONE", "FAILED"))
        for o in ordered:
            self.order_table.insert("", "end", values=(
                o["id"], o["status"], "KHAN" if o["urgent"] else "",
                " ".join(f"{p}x{q}" for p, q in o["items"].items())))

    def draw_robots(self):
        self.canvas.delete("robot")
        t = self.frame / FRAMES
        for i, (rid, x) in enumerate(self.robots.robots.items()):
            r1, c1 = x["position"]
            r0, c0 = self.previous.get(rid, x["position"])
            cell = (r0 + (r1 - r0) * t, c0 + (c1 - c0) * t)
            self.box(cell, 5, "oval", fill=COLORS[i], outline="white", width=2, tags="robot")
            label = f"{rid}\n{x['current_load']}" if x["current_load"] else rid
            self.text(cell, label, tags="robot")


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
