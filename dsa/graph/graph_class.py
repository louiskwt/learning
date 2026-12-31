class Graph:
    graph: list[list[bool]]

    # graph needs not have a root vertex
    # A simple undirected graph (no self-loops or duplicate edges) can have up to n * (n - 1) / 2 edges for n vertices.
    
    def __init__(self, num_vertices: int) -> None:
        self.graph = []
        for _ in range(num_vertices):
            nested = [False for _ in range(num_vertices)]
            self.graph.append(nested)

    def add_edge(self, u: int, v: int) -> None:
        if u < 0 or v < 0:
            return
        if u < len(self.graph) and v < len(self.graph):
            self.graph[u][v] = True
            self.graph[v][u] = True
        else:
            raise Exception("Out of bound for graph.")

    # don't touch below this line

    def edge_exists(self, u: int, v: int) -> bool:
        if u < 0 or u >= len(self.graph):
            return False
        if len(self.graph) == 0:
            return False
        row1 = self.graph[0]
        if v < 0 or v >= len(row1):
            return False
        return self.graph[u][v]
