from graph import Graph
from heap import MinHeap
from stack import Stack


def dijkstra(graph, start, end):

    distances = {}
    previous = {}

    for node in graph.get_nodes():
        distances[node] = float("inf")
        previous[node] = None

    if start not in distances or end not in distances:
        return float("inf"), []

    distances[start] = 0

    heap = MinHeap()
    heap.push((0, start))

    while not heap.is_empty():

        current_distance, current_node = heap.pop()

        if current_distance > distances[current_node]:
            continue

        if current_node == end:
            break

        for neighbor, weight in graph.get_neighbors(
            current_node
        ).items():

            distance = current_distance + weight

            if distance < distances[neighbor]:

                distances[neighbor] = distance
                previous[neighbor] = current_node

                heap.push((distance, neighbor))

    if distances[end] == float("inf"):
        return float("inf"), []

    # Reconstruct the shortest path using Stack
    stack = Stack()
    current = end

    while current is not None:
        stack.push(current)
        current = previous[current]

    path = []

    while not stack.is_empty():
        path.append(stack.pop())

    return distances[end], path


# Test Dijkstra
if __name__ == "__main__":

    campus = Graph()

    campus.add_edge("Library", "Junction", 80)
    campus.add_edge("Junction", "Main Gate", 100)

    distance, path = dijkstra(
        campus, "Library", "Main Gate"
    )

    print("Shortest Path:")
    print(" -> ".join(path))

    print("Total Distance:", distance, "meters")