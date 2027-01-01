# T1: Hệ Thống Robot Điều Phối Hàng Trong Kho

Dự án môn **Trí tuệ Nhân tạo (AI)** xây dựng hệ thống mô phỏng nhiều robot tự động hoạt động trong kho hàng: tiếp nhận đơn hàng, kiểm tra tồn kho, phân công nhiệm vụ, tối ưu thứ tự lấy hàng, tìm đường tránh chướng ngại vật, điều phối tránh va chạm giữa các robot và trình diễn trực quan bằng giao diện **Python + Tkinter**.

---

## 1. Tính năng chính

- **Mô phỏng toàn bộ vòng đời đơn hàng**: Nhận đơn (hỗ trợ đơn thường và đơn khẩn `urgent`) → Kiểm tra tồn kho & tách task theo tải trọng → Phân công robot → Tối ưu lộ trình lấy hàng → Di chuyển lấy hàng → Giao về điểm tập kết (`GIAO`) → Quay về vị trí chờ (`home`).
- **Điều phối đa robot tránh va chạm (PIBT + Reservation Table)**: 6 robot di chuyển đồng thời trên kho lớn `14x22` với cơ chế ưu tiên theo độ chờ (*aging*), trạng thái mang hàng, đơn khẩn và tự động nhường/đẩy robot chắn đường.
- **Tìm đường lại khi có vật cản động (`planning/replanner.py`)**: Hỗ trợ phát hiện ô bị chặn giữa đường và tự động tìm đường mới.
- **Giao diện trực quan (`interface/gui.py`)**:
  - Hiển thị lưới kho `14x22`, 12 kệ hàng, 3 điểm giao hàng, 6 robot di chuyển mượt theo khung hình.
  - Click chuột trái lên ô trống để **thêm/xóa vật cản trực tiếp** (tự động kiểm tra liên thông để không cắt đôi kho).
  - Bảng theo dõi trạng thái từng robot, danh sách đơn hàng và nhật ký sự kiện theo thời gian thực.
  - Menu chạy thử trực tiếp từng thuật toán AI trên kho.

---

## 2. Phân công thuật toán (6 nhóm — 18 thuật toán)

| Nhóm thuật toán | Thành viên 1 (TV1) | Thành viên 2 (TV2) | Thành viên 3 (TV3) |
| :--- | :--- | :--- | :--- |
| **1. Uninformed Search** | `BFS` (`algorithms/uninformed/bfs.py`) | `DFS` (`algorithms/uninformed/dfs.py`) | `UCS` *(dự kiến)* |
| **2. Informed Search** | `A*` (`algorithms/informed/astar.py`) | `GBFS` (`algorithms/informed/gbfs.py`) | `RBFS` *(dự kiến)* |
| **3. Local Search** | `Hill Climbing` (`algorithms/local_search/hill_climbing.py`) | `Simulated Annealing` (`algorithms/local_search/simulated_annealing.py`) | `Local Beam Search` *(dự kiến)* |
| **4. CSP** | `Backtracking` (`algorithms/csp/backtracking.py`) | `Backtracking + Forward Checking` (`algorithms/csp/forward_checking.py`) | `Backtracking + MRV` *(dự kiến)* |
| **5. Complex Environment** | `AND-OR Search` (`algorithms/complex_environment/and_or_search.py`) | `Sensorless Search` (`algorithms/complex_environment/sensorless_search.py`) | `Partially Observable` *(dự kiến)* |
| **6. Adversarial Search** | `Minimax` (`algorithms/adversarial/minimax.py`) | `Alpha-Beta Pruning` (`algorithms/adversarial/alpha_beta.py`) | `Expectimax` *(dự kiến)* |

> **Trạng thái hiện tại trong repo**: Đã hoàn thiện khung hệ thống, quản lý kho, điều phối va chạm, giao diện GUI và 12 thuật toán của TV1 & TV2. TV3 bổ sung 6 thuật toán còn lại vào đúng thư mục con trong `algorithms/` và đăng ký thêm vào `interface/gui.py`.

---

## 3. Cấu trúc thư mục

```text
Robotai/
├── main.py                                  # Vòng lặp mô phỏng CLI (hàm step() và run())
├── README.md                                # Tài liệu dự án
├── core/                                    # Dữ liệu lõi, bản đồ và mẫu kết quả chuẩn
│   ├── grid.py                              # Bản đồ chuẩn 8x10 (0=trống, 1=kệ, 2=vật cản), neighbors(), pickup_cell(), build_path()
│   ├── big_map.py                           # Bản đồ lớn 14x22 dùng cho GUI (12 kệ, 6 robot, 3 điểm giao)
│   ├── products.py                          # Danh mục sản phẩm (P001-P004), tồn kho kệ (S001-S004), điểm giao mặc định
│   ├── scenarios.py                         # 6 kịch bản test chuẩn cho 6 nhóm thuật toán
│   └── result.py                            # Hàm path_result() chuẩn hóa output tìm đường
├── algorithms/                              # 6 nhóm thuật toán AI
│   ├── uninformed/
│   │   ├── bfs.py                           # Breadth-First Search (TV1)
│   │   └── dfs.py                           # Depth-First Search (TV2)
│   ├── informed/
│   │   ├── astar.py                         # A* Search - heuristic Manhattan (TV1)
│   │   └── gbfs.py                          # Greedy Best-First Search (TV2)
│   ├── local_search/
│   │   ├── hill_climbing.py                 # Hill Climbing (TV1)
│   │   └── simulated_annealing.py           # Simulated Annealing (TV2)
│   ├── csp/
│   │   ├── backtracking.py                  # Backtracking (TV1)
│   │   └── forward_checking.py              # Backtracking + Forward Checking (TV2)
│   ├── complex_environment/
│   │   ├── and_or_search.py                 # AND-OR Graph Search (TV1)
│   │   └── sensorless_search.py             # Sensorless / Conformant Search (TV2)
│   └── adversarial/
│       ├── minimax.py                       # Minimax (TV1)
│       └── alpha_beta.py                    # Alpha-Beta Pruning (TV2)
├── management/                              # Quản lý vận hành kho
│   ├── inventory_manager.py                 # Kiểm tra tồn kho, tách đơn thành task vừa tải trọng, trừ tồn kho
│   ├── order_manager.py                     # Hàng đợi đơn hàng (ưu tiên đơn khẩn, FIFO)
│   ├── robot_manager.py                     # Quản lý trạng thái robot (IDLE, ASSIGNED, MOVING, PICKING, RETURNING)
│   └── task_allocator.py                    # Phân công đơn hàng kết hợp CSP (Backtracking) + Local Search (Hill Climbing)
├── traffic/                                 # Điều phối đa robot và tránh va chạm
│   ├── reservation_table.py                 # Bảng đặt chỗ bước tiếp theo (cấm trùng ô, cấm đổi chỗ trực tiếp)
│   └── traffic_manager.py                   # Điều phối PIBT theo độ ưu tiên (aging > mang hàng > khẩn > chờ lâu > ID)
├── planning/
│   └── replanner.py                         # Di chuyển từng bước và tự tìm đường lại khi xuất hiện vật cản mới
└── interface/
    └── gui.py                               # Giao diện mô phỏng Tkinter cho kho lớn 14x22
```

---

## 4. Hướng dẫn cài đặt và chạy

### Yêu cầu môi trường
- **Python 3.10+** (chỉ dùng thư viện chuẩn bao gồm `tkinter`, không cần cài thêm package ngoài).
- Luôn chạy lệnh từ **thư mục gốc của repo** (`Robotai/`).

### 1. Chạy giao diện mô phỏng (GUI)
```bash
python3 -m interface.gui
```
**Thao tác trên giao diện:**
- **Chạy / Dừng**: Bật hoặc tạm dừng mô phỏng tự động 6 robot xử lý đơn hàng.
- **1 bước**: Tiến đúng 1 đơn vị thời gian (`step()`).
- **Thêm đơn**: Tạo ngẫu nhiên thêm 1 đơn hàng mới (20% xác suất là đơn khẩn).
- **Làm lại**: Reset toàn bộ bản đồ, robot, tồn kho và khởi tạo lại 8 đơn mẫu.
- **Click chuột trái vào ô trống trên bản đồ**: Thêm hoặc xóa vật cản đỏ (`X`). Hệ thống tự chặn đặt vật cản tại cửa giao, ô lấy hàng, vị trí robot hoặc vị trí làm chia cắt kho.
- **Chọn thuật toán + Chạy thuật toán**: Chạy thử riêng thuật toán đã chọn và in kết quả ra khung nhật ký (với thuật toán tìm đường sẽ vẽ đường đi bằng chấm vàng trên bản đồ).

### 2. Chạy mô phỏng toàn luồng trên Terminal (CLI)
```bash
python3 main.py
```
Chạy thử 5 đơn hàng mẫu (`ORD001`–`ORD005`, gồm đơn khẩn và đơn vượt tồn kho) trên bản đồ `8x10` và in nhật ký từng bước `t=...` cùng trạng thái cuối của từng đơn.

### 3. Chạy kiểm thử riêng từng thuật toán / module
```bash
# Uninformed & Informed Search
python3 -m algorithms.uninformed.bfs
python3 -m algorithms.uninformed.dfs
python3 -m algorithms.informed.astar
python3 -m algorithms.informed.gbfs

# Local Search & CSP
python3 -m algorithms.local_search.hill_climbing
python3 -m algorithms.local_search.simulated_annealing
python3 -m algorithms.csp.backtracking
python3 -m algorithms.csp.forward_checking

# Complex Environment & Adversarial Search
python3 -m algorithms.complex_environment.and_or_search
python3 -m algorithms.complex_environment.sensorless_search
python3 -m algorithms.adversarial.minimax
python3 -m algorithms.adversarial.alpha_beta

# Tìm đường lại khi có vật cản động
python3 -m planning.replanner
```

---

## 5. Luồng hoạt động của hệ thống (`main.py`)

Ở mỗi bước thời gian `step(grid, orders, inventory, robot_manager, drops)`:
1. **Phân công (`management/task_allocator.py`)**:
   - Lấy các đơn đang ở trạng thái `WAITING` (ưu tiên `urgent=True`).
   - Kiểm tra tồn kho (`InventoryManager.can_fulfill`), tách thành các task nhỏ hơn hoặc bằng tải trọng tối đa (`split_into_tasks`).
   - Dùng **CSP (`backtracking`)** để gán các task cho các robot đang `IDLE` mà không vượt `capacity`.
   - Với mỗi robot được giao việc, dùng **Local Search (`hill_climbing`)** để sắp xếp thứ tự ghé kệ lấy hàng ngắn nhất, đồng thời trừ tồn kho giữ hàng.
2. **Cập nhật hành động của từng robot**:
   - Đang có task → di chuyển đến ô lấy hàng (`pickup_cell`), tới nơi tốn 1 bước để chuyển `PICKING` và tăng `current_load`.
   - Đã lấy đủ hàng → chuyển `RETURNING` và hướng tới điểm giao (`drops`) gần nhất; tới nơi hoàn tất task (`complete_tasks`) và trả tải về `0`.
   - Hết việc → quay về ô chờ `home` để nhường điểm giao cho robot khác rồi chuyển `IDLE`.
3. **Di chuyển tránh va chạm (`traffic/traffic_manager.py`)**:
   - Sắp xếp robot theo hàm ưu tiên `priority(robot)`.
   - Từng robot chọn ô kế tiếp gần mục tiêu nhất dựa trên `ReservationTable` (không trùng ô đích, không hoán đổi vị trí trực tiếp) và có thể đẩy robot ưu tiên thấp hơn né đường theo cơ chế PIBT.

---

## 6. Quy ước dữ liệu & Hướng dẫn tích hợp thuật toán mới

Để thuật toán của cả 3 thành viên tương thích trực tiếp với `main.py`, `planning/replanner.py` và `interface/gui.py`, các hàm cần tuân thủ đúng chữ ký và định dạng `dict` trả về:

### Quy ước bản đồ & tọa độ
- Tọa độ dùng dạng `(row, col)` (0-indexed).
- Giá trị ô trong `grid`: `0` (`FREE` — lối đi), `1` (`SHELF` — kệ hàng), `2` (`OBSTACLE` — vật cản).
- Dùng hàm tiện ích từ `core/grid.py`: `neighbors(grid, pos)`, `pickup_cell(grid, shelf)`, `build_path(parent, goal)`.

### Mẫu kết quả trả về cho từng nhóm
1. **Tìm đường (`Uninformed` & `Informed`)** — hàm nhận `(grid, start, goal)` và trả về `path_result(path, visited, t0)` từ `core/result.py`:
   ```python
   {
       "success": bool,
       "path": list[tuple[int, int]],
       "cost": int | None,
       "visited_nodes": int,
       "execution_time": float,
       "message": str,
   }
   ```
2. **Local Search** — hàm nhận `(grid, start, items)` với `items = {ma_don: o_lay_hang}`:
   ```python
   {
       "success": bool,
       "best_route": list[str],
       "total_cost": int | None,
       "iterations": int,
       "execution_time": float,
   }
   ```
3. **CSP** — hàm nhận `(capacity, orders)` với `capacity = {robot_id: tai_trong}`, `orders = {order_id: khoi_luong}`:
   ```python
   {
       "success": bool,
       "assignments": dict[str, list[str]],  # {robot_id: [order_id, ...]}
       "nodes_explored": int,
       "execution_time": float,
   }
   ```
4. **Complex Environment (`AND-OR`, `Sensorless`, `Partially Observable`)**:
   ```python
   {
       "success": bool,
       "plan": Any,
       "nodes_explored": int,
       "execution_time": float,
   }
   ```
5. **Adversarial (`Minimax`, `Alpha-Beta`, `Expectimax`)**:
   ```python
   {
       "success": bool,
       "action": str | None,       # MOVE_UP | MOVE_DOWN | MOVE_LEFT | MOVE_RIGHT | WAIT
       "position": tuple[int, int] | None,
       "value": int | float,
       "nodes_explored": int,
       "execution_time": float,
   }
   ```

### Cách gắn thuật toán mới lên giao diện (`interface/gui.py`)
- Với thuật toán tìm đường (`DFS`, `UCS`, `GBFS`, `RBFS`): import hàm và thêm 1 dòng vào dictionary `PATH_ALGOS`.
- Với các nhóm còn lại (`Simulated Annealing`, `Local Beam Search`, `Forward Checking`, `MRV`, `Sensorless`, `Partially Observable`, `Alpha-Beta`, `Expectimax`): import hàm và thêm 1 dòng vào dictionary `OTHER_ALGOS`.
