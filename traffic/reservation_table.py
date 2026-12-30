class ReservationTable:
    """Bang dat cho cho buoc tiep theo: moi o chi 1 robot, khong doi cho truc tiep."""

    def __init__(self, positions):
        self.now = dict(positions)  # {robot_id: o hien tai}
        self.at = {cell: rid for rid, cell in positions.items()}
        self.next = {}  # {robot_id: o buoc sau}

    def can_reserve(self, robot_id, cell):
        if cell in self.next.values():
            return False  # cung mot o
        other = self.at.get(cell)
        # doi cho: robot o "cell" da dat truoc o ta dang dung
        return not (other and other != robot_id and self.next.get(other) == self.now[robot_id])
