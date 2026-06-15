"""Reference implementation for Stacks and Queues."""

from collections import deque


class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()


class Queue:
    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if not self._items:
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()


def breadth_first_order(graph, start):
    seen = {start}
    order = []
    frontier = deque([start])
    while frontier:
        node = frontier.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in seen:
                seen.add(neighbor)
                frontier.append(neighbor)
    return order


def depth_first_order(graph, start):
    seen = {start}
    order = []
    frontier = Stack()
    frontier.push(start)
    while True:
        try:
            node = frontier.pop()
        except IndexError:
            break
        order.append(node)
        for neighbor in reversed(graph.get(node, [])):
            if neighbor not in seen:
                seen.add(neighbor)
                frontier.push(neighbor)
    return order
