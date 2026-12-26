def fib(n: int) -> int:
    if n <= 1:
        return n
    grandparent, parent, current = 0, 1, 0
    for _ in range(0, n - 1):
        current = grandparent + parent
        grandparent, parent = parent, current
    return current