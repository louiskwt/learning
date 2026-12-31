# O(n) for verifying TSP
def verify_tsp(paths: list[list[int]], dist: int, actual_path: list[int]) -> bool:
    if len(actual_path) != len(paths) or len(set(actual_path)) != len(paths):
        return False
    total = 0 
    for i in range(1, len(actual_path)):
        a = actual_path[i - 1]
        b = actual_path[i]
        total += paths[a][b]
    return total < dist