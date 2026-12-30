# Danh muc san pham, ke hang, diem tap ket. Vi tri = (hang, cot)
PRODUCTS = {
    "P001": {"name": "Hop linh kien", "weight": 1},
    "P002": {"name": "Thung sach", "weight": 2},
    "P003": {"name": "May in", "weight": 4},
    "P004": {"name": "Thung nuoc", "weight": 3},
}

SHELVES = {
    "S001": {"position": (1, 1), "stock": {"P001": 20, "P002": 10}},
    "S002": {"position": (2, 8), "stock": {"P003": 5}},
    "S003": {"position": (4, 4), "stock": {"P004": 8}},
    "S004": {"position": (5, 2), "stock": {"P001": 10, "P003": 3}},
}

DROP_OFF_POINT = (7, 5)
