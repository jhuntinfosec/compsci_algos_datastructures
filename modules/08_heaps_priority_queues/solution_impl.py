"""Reference implementation for Heaps and Priority Queues."""

class MinPriorityQueue:
    def __init__(self):
        self._heap = []

    def push(self, priority, item):
        self._heap.append((priority, item))
        self._sift_up(len(self._heap) - 1)

    def pop(self):
        if not self._heap:
            raise IndexError("pop from empty priority queue")
        if len(self._heap) == 1:
            return self._heap.pop()
        root = self._heap[0]
        self._heap[0] = self._heap.pop()
        self._sift_down(0)
        return root

    def update_priority(self, item, new_priority):
        for idx, (_, val) in enumerate(self._heap):
            if val == item:
                old_priority = self._heap[idx][0]
                self._heap[idx] = (new_priority, item)
                if new_priority < old_priority:
                    self._sift_up(idx)
                else:
                    self._sift_down(idx)
                return True
        return False

    def _sift_up(self, idx):
        parent = (idx - 1) // 2
        while idx > 0 and self._heap[idx][0] < self._heap[parent][0]:
            self._heap[idx], self._heap[parent] = self._heap[parent], self._heap[idx]
            idx = parent
            parent = (idx - 1) // 2

    def _sift_down(self, idx):
        n = len(self._heap)
        while True:
            smallest = idx
            left = 2 * idx + 1
            right = 2 * idx + 2
            if left < n and self._heap[left][0] < self._heap[smallest][0]:
                smallest = left
            if right < n and self._heap[right][0] < self._heap[smallest][0]:
                smallest = right
            if smallest == idx:
                break
            self._heap[idx], self._heap[smallest] = self._heap[smallest], self._heap[idx]
            idx = smallest


def heapsort(values):
    pq = MinPriorityQueue()
    for val in values:
        pq.push(val, val)
    return [pq.pop()[1] for _ in range(len(values))]


def is_min_heap(values):
    return all(
        values[parent] <= values[child]
        for parent in range(len(values))
        for child in (2 * parent + 1, 2 * parent + 2)
        if child < len(values)
    )
