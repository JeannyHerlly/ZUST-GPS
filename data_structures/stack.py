
class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]


# Test Stack
if __name__ == "__main__":
    stack = Stack()

    stack.push("Main Gate")
    stack.push("Junction")
    stack.push("Library")

    print("Stack Results:")

    while not stack.is_empty():
        print(stack.pop())
