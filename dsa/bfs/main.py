class Graph:
    # use BFS if the solution is likely very shallow in a tree-based graph
    # use BFS for a search space of potentially infinite depth
    def breadth_first_search(self, v: str) -> list[str]:
        visited = []
        to_explore = []
        to_explore.append(v)
        while len(to_explore) > 0:
            next_v = to_explore[0]
            del to_explore[0]
            visited.append(next_v)
            neighbors = sorted(self.graph[next_v])
            for neighbor in neighbors:
                if neighbor not in visited and neighbor not in to_explore:
                    to_explore.append(neighbor)
        return visited


    # don't touch below this line

    def __init__(self) -> None:
        self.graph = {}

    def add_edge(self, u: str, v: str) -> None:
        if u in self.graph:
            self.graph[u].add(v)
        else:
            self.graph[u] = {v}
        if v in self.graph:
            self.graph[v].add(u)
        else:
            self.graph[v] = {u}

    def __repr__(self) -> str:
        result = ""
        for key in self.graph:
            result += f"Vertex: '{key}'\n"
            for v in sorted(self.graph[key]):
                result += f"has an edge leading to --> {v} \n"
        return result
