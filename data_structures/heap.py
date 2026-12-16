
class MinHeap:
    def __init__(self):
        self.heap = []

    def is_empty(self):
        return len(self.heap) == 0

    def push(self, item):
        self.heap.append(item)
        self._upHeap(len(self.heap) - 1)

    def pop(self):
        if self.is_empty():
            return None

        smallest = self.heap[0]
        last_item = self.heap.pop()

        if not self.is_empty():
            self.heap[0] = last_item
            self._downHeap(0)

        return smallest

    def _upHeap(self, index):
        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index] < self.heap[parent]:
                self.heap[index], self.heap[parent] = \
                    self.heap[parent], self.heap[index]
                index = parent
            else:
                break

    def _downHeap(self, index):
        size = len(self.heap)

        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index

            if left < size and self.heap[left] < self.heap[smallest]:
                smallest = left

            if right < size and self.heap[right] < self.heap[smallest]:
                smallest = right

            if smallest == index:
                break

            self.heap[index], self.heap[smallest] = \
                self.heap[smallest], self.heap[index]

            index = smallest


# Test Min-Heap
if __name__ == "__main__":
    heap = MinHeap()

    heap.push((100, "Main Gate"))
    heap.push((0, "Library"))
    heap.push((80, "Junction"))

    print("Min-Heap Results:")

    while not heap.is_empty():
        print(heap.pop())
