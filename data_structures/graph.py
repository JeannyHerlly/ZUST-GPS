
class Graph:
    def __init__(self):
        self.graph = {}

    def add_node(self, node):
        if node not in self.graph:
            self.graph[node] = {}

    def add_edge(self, node1, node2, distance):
        self.add_node(node1)
        self.add_node(node2)

        self.graph[node1][node2] = distance
        self.graph[node2][node1] = distance

    def get_neighbors(self, node):
        return self.graph.get(node, {})

    def get_nodes(self):
        return list(self.graph.keys())


# Test graph
if __name__ == "__main__":
    campus = Graph()

    campus.add_edge("Library", "Junction", 80)
    campus.add_edge("Junction", "Main Gate", 100)

    print("Campus Graph:")
    print(campus.graph)

    print("Campus Nodes:")
    print(campus.get_nodes())

    print("Library Neighbors:")
    print(campus.get_neighbors("Library"))
