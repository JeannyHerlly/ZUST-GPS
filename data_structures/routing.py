import math
from graph import Graph
from navigation import find_route


def build_graph(nodes, edges):
    graph = Graph()

    for node_id in nodes:
        graph.add_node(node_id)

    for a, b, w in edges:
        if a not in nodes or b not in nodes:
            raise KeyError(f"Unknown node in edge: {a}, {b}")

        w = float(w)

        if not math.isfinite(w) or w < 0:
            raise ValueError("Invalid edge weight.")

        graph.add_edge(a, b, w)

    return graph


def find_shortest_route(nodes, edges, start_id, end_id):

    if start_id not in nodes:
        raise ValueError(f"Unknown start node: {start_id}")

    if end_id not in nodes:
        raise ValueError(f"Unknown destination node: {end_id}")

    graph = build_graph(nodes, edges)

    result = find_route(graph, start_id, end_id)

    if not result["success"]:
        raise ValueError("No walkable route exists between these locations.")

    return {
        "path": result["path"],
        "distance_m": round(result["distance"], 2)
    }