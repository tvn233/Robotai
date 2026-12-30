# Robot dieu phoi hang trong kho

Chay tu thu muc goc, dang: python -m algorithms.uninformed.bfs

## Thu muc
- core/: ban do, du lieu, mau ket qua
- algorithms/<nhom>/: uninformed, informed, local_search, csp, complex_environment, adversarial
- planning/: tim lai duong
- management/: ton kho, hang doi don, robot, phan cong
- traffic/: dat cho truoc, uu tien, tranh va cham
- main.py: chay ca luong (python main.py). Giao dien goi ham step() trong main.py roi ve lai
- simulation/, giao dien: lam sau

## Mau ket qua
- Tim duong: success, path, cost, visited_nodes, execution_time, message (dung core/result.py)
- Local Search: success, best_route, total_cost, iterations, execution_time
- CSP: success, assignments {robot: [don]}, nodes_explored, execution_time
- AND-OR: success, plan, nodes_explored, execution_time
- Adversarial: success, action, position, value, nodes_explored, execution_time
