class Graph:
    def adjacent_nodes(self, node: int) -> set[int]:
        if node not in self.graph:
            raise Exception("Node doesn't exist")
        else:
            adj_nodes = set()
            for n in self.graph[node]:
                adj_nodes.add(n)
            return adj_nodes

    # don't touch below this line

    def __init__(self) -> None:
        self.graph = {}

    def add_edge(self, u: int, v: int) -> None:
        if u in self.graph:
            self.graph[u].add(v)
        else:
            self.graph[u] = {v}
        if v in self.graph:
            self.graph[v].add(u)
        else:
            self.graph[v] = {u}
