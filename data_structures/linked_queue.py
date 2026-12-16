class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedQueue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    def is_empty(self):
        return self.front is None

    def enqueue(self, data):
        new_node = Node(data)

        if self.is_empty():
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

        self.size += 1

    def dequeue(self):
        if self.is_empty():
            return None

        data = self.front.data
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        self.size -= 1
        return data

    def peek(self):
        if self.is_empty():
            return None

        return self.front.data


# Test LinkedQueue
if __name__ == "__main__":
    queue = LinkedQueue()

    queue.enqueue(("N175", "N006"))
    queue.enqueue(("N002", "N003"))
    queue.enqueue(("N006", "N175"))

    print("Navigation Request Queue:")
    print("Total Requests:", queue.size)

    while not queue.is_empty():
        start, destination = queue.dequeue()
        print("Processing:", start, "->", destination)

    print("Queue Empty:", queue.is_empty())