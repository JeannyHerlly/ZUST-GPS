from graph import Graph
from dijkstra import dijkstra
from linked_queue import LinkedQueue


def find_route(graph, start, destination):
    distance, path = dijkstra(graph, start, destination)

    if not path:
        return {
            "success": False,
            "distance": None,
            "walking_time": None,
            "path": []
        }

    walking_speed = 75  # meters per minute
    walking_time = distance / walking_speed

    return {
        "success": True,
        "distance": distance,
        "walking_time": round(walking_time, 2),
        "path": path
    }


def process_requests(graph, requests):
    queue = LinkedQueue()
    results = []

    for request in requests:
        queue.enqueue(request)

    while not queue.is_empty():
        start, destination = queue.dequeue()
        result = find_route(graph, start, destination)
        results.append(result)

    return results


# Test Navigation
if __name__ == "__main__":
    campus = Graph()

    campus.add_edge("Library", "Junction", 80)
    campus.add_edge("Junction", "Main Gate", 100)

    result = find_route(campus, "Library", "Main Gate")

    print("Navigation Results:")
    print("Success:", result["success"])
    print("Distance:", result["distance"], "meters")
    print("Walking Time:", result["walking_time"], "minutes")
    print("Route:", " -> ".join(result["path"]))