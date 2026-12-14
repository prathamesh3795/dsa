class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v):
        if u not in self.graph:
            self.graph[u] = []
        self.graph[u].append(v)

    def dfs(self, node, visited=None):
        if visited is None:
            visited = set()

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            for i in self.graph.get(node, []):
                self.dfs(i, visited)


# Main program
g = Graph()

g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "D")
g.add_edge("B", "E")
g.add_edge("C", "F")

print("DFS Traversal:")
g.dfs("A")