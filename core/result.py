# Mau ket qua chung cho thuat toan tim duong
import time


def path_result(path, visited, t0):
    ok = path is not None
    return {"success": ok,
            "path": path or [],
            "cost": len(path) - 1 if ok else None,
            "visited_nodes": visited,
            "execution_time": time.perf_counter() - t0,
            "message": "Path found" if ok else "No valid path found"}
