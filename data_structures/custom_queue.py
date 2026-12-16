class Queue:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            return None
        return self.items.pop(0)

    def peek(self):
        if self.is_empty():
            return None
        return self.items[0]


# Test Queue
if __name__ == "__main__":
    queue = Queue()

    queue.enqueue("Library")
    queue.enqueue("Junction")
    queue.enqueue("Main Gate")

    print("Queue Results:")

    while not queue.is_empty():
        print(queue.dequeue())