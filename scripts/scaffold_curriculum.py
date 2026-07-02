from __future__ import annotations

import ast
from pathlib import Path
import shutil
from textwrap import dedent


ROOT = Path(__file__).resolve().parents[1]


MODULES = [
    ("00_big_o_and_measurement", "Big O and Measurement", "runtime growth, memory tradeoffs, timing experiments, and asymptotic notation"),
    ("01_memory_arrays_strings", "Memory, Arrays, and Strings", "references, arrays/lists, strings, and insertion sort"),
    ("02_binary_search", "Binary Search", "linear scan, binary search, missing values, and boundary conditions"),
    ("03_recursion_and_invariants", "Recursion and Invariants", "recursive decomposition, base cases, and loop invariants"),
    ("04_linked_lists", "Linked Lists", "nodes, references, singly linked lists, and local pointer updates"),
    ("05_stacks_and_queues", "Stacks and Queues", "LIFO/FIFO APIs, array implementations, DFS, and BFS"),
    ("06_binary_search_trees", "Binary Search Trees", "ordered trees, search, insert, traversal, and balance risks"),
    ("07_tries", "Tries", "character-by-character lookup, prefix search, insertion, and autocomplete"),
    ("08_heaps_priority_queues", "Heaps and Priority Queues", "heap invariants, push/pop, priority queues, and heapsort"),
    ("09_grids_spatial_search", "Grids and Spatial Search", "nearest-neighbor search, grid bins, pruning, and tuning"),
    ("10_spatial_trees", "Spatial Trees", "quadtrees, k-d trees, spatial bounds, and nearest-neighbor search"),
    ("11_hash_tables", "Hash Tables", "hashing, collisions, chaining, probing, load factor, and resizing"),
    ("12_caches", "Caches", "cache lookup, LRU eviction, recency updates, and capacity tradeoffs"),
    ("13_b_trees", "B-Trees", "multi-key search trees, node splitting, and disk-friendly branching"),
    ("14_bloom_filters", "Bloom Filters", "compact membership tests, false positives, and tuning"),
    ("15_skip_lists", "Skip Lists", "randomized levels, fast search, insertion, and deletion"),
    ("16_graphs", "Graphs", "graph representations, BFS/DFS, Dijkstra, Prim, and topological sort"),
    ("17_sorting_algorithms", "Sorting Algorithms", "divide-and-conquer, Merge Sort, Quick Sort, pivot choices, stability, and recursion tree"),
    ("18_greedy_dynamic_programming", "Greedy and Dynamic Programming", "greedy choices, knapsack, coin change, tabulation, and memoization"),
    ("19_disjoint_set_union", "Disjoint Set Union (DSU)", "union-find, path compression, rank, and Kruskal's MST algorithm"),
    ("20_capstone_tradeoffs", "Capstone: Data Structure Tradeoffs", "choosing structures by workload, amortized cost, tuning, and randomness"),
]


SOLUTION_IMPL = {
    "00_big_o_and_measurement": '''
def constant_lookup(values, index):
    """Return one item by index."""
    if index < 0 or index >= len(values):
        raise IndexError("index out of range")
    return values[index]


def linear_contains(values, target):
    """Return True if target is present using a linear scan."""
    for value in values:
        if value == target:
            return True
    return False


def count_operations_for_nested_loop(n):
    """Count the body executions of a triangular nested loop."""
    count = 0
    for i in range(n):
        for _ in range(i + 1):
            count += 1
    return count
''',
    "01_memory_arrays_strings": '''
def insertion_sort(values):
    """Return a sorted copy using insertion sort."""
    result = list(values)
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1
        while j >= 0 and result[j] > current:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def reverse_string(text):
    """Return text reversed without mutating the original string."""
    return "".join(text[i] for i in range(len(text) - 1, -1, -1))


def shallow_alias_demo(values):
    """Show that two names can refer to the same list object."""
    alias = values
    alias.append("added-through-alias")
    return values
''',
    "02_binary_search": '''
def linear_search(values, target):
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1


def binary_search(values, target):
    low = 0
    high = len(values) - 1
    while low <= high:
        mid = (low + high) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def lower_bound(values, target):
    low = 0
    high = len(values)
    while low < high:
        mid = (low + high) // 2
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low
''',
    "03_recursion_and_invariants": '''
def factorial(n):
    if n < 0:
        raise ValueError("factorial is undefined for negative values")
    if n in (0, 1):
        return 1
    return n * factorial(n - 1)


def recursive_sum(values, start=0):
    if start >= len(values):
        return 0
    return values[start] + recursive_sum(values, start + 1)


def is_sorted(values):
    for i in range(1, len(values)):
        if values[i - 1] > values[i]:
            return False
    return True
''',
    "04_linked_lists": '''
from dataclasses import dataclass


@dataclass
class Node:
    value: object
    next: "Node | None" = None


class LinkedList:
    def __init__(self):
        self.head = None

    def prepend(self, value):
        self.head = Node(value, self.head)

    def append(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = node

    def delete(self, value):
        previous = None
        current = self.head
        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                return True
            previous = current
            current = current.next
        return False

    def to_list(self):
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values
''',
    "05_stacks_and_queues": '''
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
''',
    "06_binary_search_trees": '''
from dataclasses import dataclass


@dataclass
class BSTNode:
    key: int
    left: "BSTNode | None" = None
    right: "BSTNode | None" = None


def insert(root, key):
    if root is None:
        return BSTNode(key)
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    return root


def contains(root, key):
    current = root
    while current is not None:
        if key == current.key:
            return True
        current = current.left if key < current.key else current.right
    return False


def inorder(root, acc=None):
    if acc is None:
        acc = []
    if root is not None:
        inorder(root.left, acc)
        acc.append(root.key)
        inorder(root.right, acc)
    return acc
''',
    "07_tries": '''
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def add(self, word):
        node = self.root
        for char in word:
            node = node.children.setdefault(char, TrieNode())
        node.is_word = True

    def contains(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_word

    def starts_with(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True

    def autocomplete(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]
        
        results = []
        def dfs(curr, path):
            if curr.is_word:
                results.append(path)
            for char, next_node in sorted(curr.children.items()):
                dfs(next_node, path + char)
        
        dfs(node, prefix)
        return results
''',
    "08_heaps_priority_queues": '''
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
''',
    "09_grids_spatial_search": '''
from math import dist, floor


def nearest_linear(points, query):
    if not points:
        return None
    return min(points, key=lambda point: dist(point, query))


def grid_cell(point, cell_size):
    return (floor(point[0] / cell_size), floor(point[1] / cell_size))


def build_grid(points, cell_size):
    grid = {}
    for point in points:
        grid.setdefault(grid_cell(point, cell_size), []).append(point)
    return grid


def nearest_grid(grid, cell_size, query):
    if not grid:
        return None
    q_cell = grid_cell(query, cell_size)
    best_point = None
    best_dist = float("inf")
    
    if q_cell in grid:
        for pt in grid[q_cell]:
            d = dist(pt, query)
            if d < best_dist:
                best_dist = d
                best_point = pt
                
    for cell, pts in grid.items():
        cx, cy = cell
        cell_x_min = cx * cell_size
        cell_x_max = (cx + 1) * cell_size
        cell_y_min = cy * cell_size
        cell_y_max = (cy + 1) * cell_size
        
        closest_x = max(cell_x_min, min(query[0], cell_x_max))
        closest_y = max(cell_y_min, min(query[1], cell_y_max))
        min_cell_dist = dist((closest_x, closest_y), query)
        
        if min_cell_dist < best_dist:
            for pt in pts:
                d = dist(pt, query)
                if d < best_dist:
                    best_dist = d
                    best_point = pt
    return best_point
''',
    "10_spatial_trees": '''
from math import dist


def kd_tree(points, depth=0):
    if not points:
        return None
    axis = depth % len(points[0])
    ordered = sorted(points, key=lambda point: point[axis])
    mid = len(ordered) // 2
    return {
        "point": ordered[mid],
        "axis": axis,
        "left": kd_tree(ordered[:mid], depth + 1),
        "right": kd_tree(ordered[mid + 1 :], depth + 1),
    }


def nearest_in_tree(tree, query, best=None):
    if tree is None:
        return best
    point = tree["point"]
    if best is None or dist(point, query) < dist(best, query):
        best = point
    axis = tree["axis"]
    first, second = ("left", "right") if query[axis] < point[axis] else ("right", "left")
    best = nearest_in_tree(tree[first], query, best)
    if abs(query[axis] - point[axis]) < dist(best, query):
        best = nearest_in_tree(tree[second], query, best)
    return best
''',
    "11_hash_tables": '''
class HashTable:
    def __init__(self, capacity=8, load_factor_threshold=0.75):
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0
        self._load_factor_threshold = load_factor_threshold

    def _bucket(self, key, buckets=None):
        if buckets is None:
            buckets = self._buckets
        return buckets[hash(key) % len(buckets)]

    def set(self, key, value):
        bucket = self._bucket(key)
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size / len(self._buckets) > self._load_factor_threshold:
            self._resize(len(self._buckets) * 2)

    def get(self, key, default=None):
        for existing_key, value in self._bucket(key):
            if existing_key == key:
                return value
        return default

    def contains(self, key):
        marker = object()
        return self.get(key, marker) is not marker

    def _resize(self, new_capacity):
        new_buckets = [[] for _ in range(new_capacity)]
        for bucket in self._buckets:
            for key, value in bucket:
                new_bucket = self._bucket(key, new_buckets)
                new_bucket.append((key, value))
        self._buckets = new_buckets

    def capacity(self):
        return len(self._buckets)
''',
    "12_caches": '''
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self._items = OrderedDict()

    def get(self, key):
        if key not in self._items:
            return None
        self._items.move_to_end(key)
        return self._items[key]

    def put(self, key, value):
        if key in self._items:
            self._items.move_to_end(key)
        self._items[key] = value
        if len(self._items) > self.capacity:
            self._items.popitem(last=False)

    def keys_oldest_to_newest(self):
        return list(self._items.keys())
''',
    "13_b_trees": '''
from dataclasses import dataclass, field


@dataclass
class BTreeNode:
    leaf: bool = True
    keys: list = field(default_factory=list)
    children: list = field(default_factory=list)


def split_full_node(keys):
    if len(keys) % 2 == 0:
        raise ValueError("use an odd number of keys so one median is promoted")
    ordered = sorted(keys)
    middle = len(ordered) // 2
    return ordered[middle], ordered[:middle], ordered[middle + 1 :]


def search_node(keys, target):
    for index, key in enumerate(keys):
        if target == key:
            return index
        if target < key:
            return index
    return len(keys)


def btree_contains(root, target):
    node = root
    while node is not None:
        keys = node.get("keys", []) if isinstance(node, dict) else node.keys
        index = search_node(keys, target)
        if index < len(keys) and keys[index] == target:
            return True
        children = node.get("children", []) if isinstance(node, dict) else node.children
        node = children[index] if children else None
    return False


class BTree:
    def __init__(self, minimum_degree=2):
        if minimum_degree < 2:
            raise ValueError("minimum_degree must be at least 2")
        self.minimum_degree = minimum_degree
        self.root = BTreeNode()

    def contains(self, key):
        return self._contains(self.root, key)

    def _contains(self, node, key):
        index = search_node(node.keys, key)
        if index < len(node.keys) and node.keys[index] == key:
            return True
        if node.leaf:
            return False
        return self._contains(node.children[index], key)

    def insert(self, key):
        root = self.root
        max_keys = 2 * self.minimum_degree - 1
        if len(root.keys) == max_keys:
            new_root = BTreeNode(leaf=False, children=[root])
            self.root = new_root
            self._split_child(new_root, 0)
        self._insert_non_full(self.root, key)

    def _split_child(self, parent, child_index):
        degree = self.minimum_degree
        child = parent.children[child_index]
        sibling = BTreeNode(leaf=child.leaf)
        median = child.keys[degree - 1]
        sibling.keys = child.keys[degree:]
        child.keys = child.keys[: degree - 1]
        if not child.leaf:
            sibling.children = child.children[degree:]
            child.children = child.children[:degree]
        parent.keys.insert(child_index, median)
        parent.children.insert(child_index + 1, sibling)

    def _insert_non_full(self, node, key):
        index = len(node.keys) - 1
        if node.leaf:
            node.keys.append(None)
            while index >= 0 and key < node.keys[index]:
                node.keys[index + 1] = node.keys[index]
                index -= 1
            if index >= 0 and node.keys[index] == key:
                node.keys.pop()
                return
            node.keys[index + 1] = key
            return

        while index >= 0 and key < node.keys[index]:
            index -= 1
        if index >= 0 and node.keys[index] == key:
            return
        index += 1
        if len(node.children[index].keys) == 2 * self.minimum_degree - 1:
            self._split_child(node, index)
            if key > node.keys[index]:
                index += 1
            elif key == node.keys[index]:
                return
        self._insert_non_full(node.children[index], key)

    def traverse(self):
        return self._traverse(self.root)

    def _traverse(self, node):
        values = []
        for index, key in enumerate(node.keys):
            if not node.leaf:
                values.extend(self._traverse(node.children[index]))
            values.append(key)
        if not node.leaf:
            values.extend(self._traverse(node.children[-1]))
        return values
''',
    "14_bloom_filters": '''
class BloomFilter:
    def __init__(self, size=32, hash_count=3):
        self.size = size
        self.hash_count = hash_count
        self.bits = [False] * size

    def _indexes(self, item):
        text = str(item)
        for seed in range(self.hash_count):
            yield hash((seed, text)) % self.size

    def add(self, item):
        for index in self._indexes(item):
            self.bits[index] = True

    def might_contain(self, item):
        return all(self.bits[index] for index in self._indexes(item))


def false_positive_possible():
    return True
''',
    "15_skip_lists": '''
import random


def random_level(probability=0.5, max_level=16, rng=None):
    rng = rng or random
    level = 1
    while level < max_level and rng.random() < probability:
        level += 1
    return level


def skip_search(levels, target):
    for level in reversed(levels):
        for value in level:
            if value == target:
                return True
            if value > target:
                break
    return False


def bottom_level(values):
    return sorted(values)


class SkipNode:
    def __init__(self, value, level):
        self.value = value
        self.forward = [None] * level


class SkipList:
    def __init__(self, probability=0.5, max_level=8, rng=None):
        self.probability = probability
        self.max_level = max_level
        self.rng = rng or random
        self.level = 1
        self.head = SkipNode(None, max_level)

    def contains(self, value):
        current = self.head
        for level in range(self.level - 1, -1, -1):
            while current.forward[level] and current.forward[level].value < value:
                current = current.forward[level]
        current = current.forward[0]
        return current is not None and current.value == value

    def insert(self, value):
        update = [None] * self.max_level
        current = self.head
        for level in range(self.level - 1, -1, -1):
            while current.forward[level] and current.forward[level].value < value:
                current = current.forward[level]
            update[level] = current
        current = current.forward[0]
        if current is not None and current.value == value:
            return False
        node_level = random_level(self.probability, self.max_level, self.rng)
        if node_level > self.level:
            for level in range(self.level, node_level):
                update[level] = self.head
            self.level = node_level
        node = SkipNode(value, node_level)
        for level in range(node_level):
            node.forward[level] = update[level].forward[level]
            update[level].forward[level] = node
        return True

    def delete(self, value):
        update = [None] * self.max_level
        current = self.head
        for level in range(self.level - 1, -1, -1):
            while current.forward[level] and current.forward[level].value < value:
                current = current.forward[level]
            update[level] = current
        current = current.forward[0]
        if current is None or current.value != value:
            return False
        for level in range(self.level):
            if update[level].forward[level] is not current:
                continue
            update[level].forward[level] = current.forward[level]
        while self.level > 1 and self.head.forward[self.level - 1] is None:
            self.level -= 1
        return True

    def to_list(self):
        values = []
        current = self.head.forward[0]
        while current is not None:
            values.append(current.value)
            current = current.forward[0]
        return values
''',
    "16_graphs": '''
from collections import deque
import heapq


def bfs(graph, start):
    seen = {start}
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    return order


def dfs(graph, start):
    seen = set()
    order = []

    def visit(node):
        if node in seen:
            return
        seen.add(node)
        order.append(node)
        for neighbor in graph.get(node, []):
            visit(neighbor)

    visit(start)
    return order


def dijkstra(graph, start):
    distances = {start: 0}
    heap = [(0, start)]
    while heap:
        distance, node = heapq.heappop(heap)
        if distance != distances[node]:
            continue
        for neighbor, weight in graph.get(node, []):
            new_distance = distance + weight
            if new_distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_distance
                heapq.heappush(heap, (new_distance, neighbor))
    return distances


def prim_mst(graph, start):
    visited = {start}
    edges = []
    total_weight = 0
    heap = [(weight, start, neighbor) for neighbor, weight in graph.get(start, [])]
    heapq.heapify(heap)
    while heap:
        weight, source, target = heapq.heappop(heap)
        if target in visited:
            continue
        visited.add(target)
        edges.append((source, target, weight))
        total_weight += weight
        for neighbor, next_weight in graph.get(target, []):
            if neighbor not in visited:
                heapq.heappush(heap, (next_weight, target, neighbor))
    return total_weight, edges


def topological_sort(graph):
    indegree = {node: 0 for node in graph}
    for neighbors in graph.values():
        for neighbor in neighbors:
            indegree[neighbor] = indegree.get(neighbor, 0) + 1
    ready = deque(node for node, degree in indegree.items() if degree == 0)
    order = []
    while ready:
        node = ready.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                ready.append(neighbor)
    if len(order) != len(indegree):
        raise ValueError("graph contains a cycle")
    return order
''',
    "17_sorting_algorithms": '''
def merge_sort(values):
    if len(values) <= 1:
        return list(values)
    mid = len(values) // 2
    left = merge_sort(values[:mid])
    right = merge_sort(values[mid:])
    
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(values):
    def _quick_sort(arr, low, high):
        if low < high:
            pivot_idx = _partition(arr, low, high)
            _quick_sort(arr, low, pivot_idx - 1)
            _quick_sort(arr, pivot_idx + 1, high)

    def _partition(arr, low, high):
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1

    result = list(values)
    _quick_sort(result, 0, len(result) - 1)
    return result
''',
    "18_greedy_dynamic_programming": '''
def fractional_knapsack(items, capacity):
    sorted_items = sorted(items, key=lambda x: x[0] / x[1], reverse=True)
    total_value = 0.0
    current_weight = 0
    for value, weight in sorted_items:
        if current_weight + weight <= capacity:
            current_weight += weight
            total_value += value
        else:
            remaining = capacity - current_weight
            total_value += value * (remaining / weight)
            break
    return total_value


def coin_change(coins, amount):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for coin in coins:
        for i in range(coin, amount + 1):
            if dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
    return dp[amount] if dp[amount] != float("inf") else -1
''',
    "19_disjoint_set_union": '''
class DSU:
    def __init__(self, elements):
        self.parent = {el: el for el in elements}
        self.rank = {el: 0 for el in elements}

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x == root_y:
            return False
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1
        return True


def kruskal_mst(vertices, edges):
    dsu = DSU(vertices)
    mst_edges = []
    total_weight = 0
    sorted_edges = sorted(edges, key=lambda x: x[2])
    for u, v, w in sorted_edges:
        if dsu.union(u, v):
            mst_edges.append((u, v, w))
            total_weight += w
    return total_weight, mst_edges
''',
    "20_capstone_tradeoffs": '''
def recommend_structure(workload):
    needs_order = workload.get("ordered_iteration", False)
    many_prefix_queries = workload.get("prefix_queries", False)
    bounded_capacity = workload.get("bounded_capacity", False)
    approximate_membership = workload.get("approximate_membership", False)
    if approximate_membership:
        return "bloom_filter"
    if many_prefix_queries:
        return "trie"
    if bounded_capacity:
        return "lru_cache"
    if needs_order:
        return "binary_search_tree"
    return "hash_table"


def amortized_append_cost(appends, resize_costs):
    if appends <= 0:
        raise ValueError("appends must be positive")
    return (appends + sum(resize_costs)) / appends
''',
}


TESTS = {
    "00_big_o_and_measurement": '''
def test_operation_counts(solution):
    assert solution.constant_lookup([10, 20, 30], 1) == 20
    assert solution.linear_contains([1, 2, 3], 4) is False
    assert solution.count_operations_for_nested_loop(4) == 10
''',
    "01_memory_arrays_strings": '''
def test_arrays_and_strings(solution):
    assert solution.insertion_sort([3, 1, 2]) == [1, 2, 3]
    assert solution.reverse_string("python") == "nohtyp"
    values = []
    assert solution.shallow_alias_demo(values) == ["added-through-alias"]
''',
    "02_binary_search": '''
def test_binary_search(solution):
    values = [1, 3, 5, 7]
    assert solution.linear_search(values, 5) == 2
    assert solution.binary_search(values, 2) == -1
    assert solution.lower_bound(values, 6) == 3
''',
    "03_recursion_and_invariants": '''
def test_recursion(solution):
    assert solution.factorial(5) == 120
    assert solution.recursive_sum([1, 2, 3]) == 6
    assert solution.is_sorted([1, 1, 2]) is True
    assert solution.is_sorted([2, 1]) is False
''',
    "04_linked_lists": '''
def test_linked_list(solution):
    items = solution.LinkedList()
    items.append("b")
    items.prepend("a")
    items.append("c")
    assert items.to_list() == ["a", "b", "c"]
    assert items.delete("b") is True
    assert items.delete("x") is False
    assert items.to_list() == ["a", "c"]
''',
    "05_stacks_and_queues": '''
def test_stack_queue_and_bfs(solution):
    stack = solution.Stack()
    stack.push(1)
    stack.push(2)
    assert stack.pop() == 2
    queue = solution.Queue()
    queue.enqueue("a")
    queue.enqueue("b")
    assert queue.dequeue() == "a"
    graph = {"a": ["b", "c"], "b": ["d"]}
    assert solution.breadth_first_order(graph, "a") == ["a", "b", "c", "d"]
    assert solution.depth_first_order(graph, "a") == ["a", "b", "d", "c"]
''',
    "06_binary_search_trees": '''
def test_bst(solution):
    root = None
    for key in [5, 3, 7, 4]:
        root = solution.insert(root, key)
    assert solution.contains(root, 4) is True
    assert solution.contains(root, 6) is False
    assert solution.inorder(root) == [3, 4, 5, 7]
''',
    "07_tries": '''
def test_trie(solution):
    trie = solution.Trie()
    trie.add("data")
    trie.add("date")
    trie.add("dog")
    assert trie.contains("data") is True
    assert trie.contains("dat") is False
    assert trie.starts_with("dat") is True
    assert trie.autocomplete("da") == ["data", "date"]
''',
    "08_heaps_priority_queues": '''
def test_heap(solution):
    queue = solution.MinPriorityQueue()
    queue.push(2, "later")
    queue.push(1, "first")
    assert queue.update_priority("later", 0) is True
    assert queue.pop() == (0, "later")
    assert queue.pop() == (1, "first")
    assert solution.heapsort([4, 1, 3]) == [1, 3, 4]
    assert solution.is_min_heap([1, 3, 2, 7]) is True
''',
    "09_grids_spatial_search": '''
def test_grid(solution):
    points = [(0, 0), (5, 5), (2, 1)]
    assert solution.nearest_linear(points, (1, 1)) == (2, 1)
    assert solution.grid_cell((5.9, 4.0), 2) == (2, 2)
    grid = solution.build_grid(points, 2)
    assert grid[(0, 0)] == [(0, 0)]
    assert solution.nearest_grid(grid, 2, (1, 1)) == (2, 1)
''',
    "10_spatial_trees": '''
def test_kd_tree(solution):
    points = [(0, 0), (5, 5), (2, 1), (9, 9)]
    tree = solution.kd_tree(points)
    assert solution.nearest_in_tree(tree, (1, 1)) in {(0, 0), (2, 1)}
''',
    "11_hash_tables": '''
def test_hash_table(solution):
    table = solution.HashTable(capacity=4)
    table.set("a", 1)
    table.set("b", 2)
    table.set("c", 3)
    assert table.capacity() == 4
    table.set("d", 4)
    assert table.capacity() == 8
    assert table.get("a") == 1
    assert table.get("d") == 4
    assert table.contains("b") is True
    assert table.get("missing", 99) == 99
''',
    "12_caches": '''
def test_lru_cache(solution):
    cache = solution.LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == 1
    cache.put("c", 3)
    assert cache.get("b") is None
    assert cache.keys_oldest_to_newest() == ["a", "c"]
''',
    "13_b_trees": '''
def test_btree_helpers(solution):
    promoted, left, right = solution.split_full_node([3, 1, 2])
    assert (promoted, left, right) == (2, [1], [3])
    assert solution.search_node([10, 20, 30], 25) == 2
    root = {"keys": [10], "children": [{"keys": [5]}, {"keys": [20]}]}
    assert solution.btree_contains(root, 20) is True
    tree = solution.BTree(minimum_degree=2)
    for key in [10, 20, 5, 6, 12, 30, 7, 17]:
        tree.insert(key)
    assert tree.contains(6) is True
    assert tree.contains(99) is False
    assert tree.traverse() == [5, 6, 7, 10, 12, 17, 20, 30]
''',
    "14_bloom_filters": '''
def test_bloom_filter(solution):
    bloom = solution.BloomFilter(size=64, hash_count=4)
    bloom.add("python")
    assert bloom.might_contain("python") is True
    assert solution.false_positive_possible() is True
''',
    "15_skip_lists": '''
def test_skip_list_helpers(solution):
    class FakeRng:
        def __init__(self):
            self.values = iter([0.1, 0.1, 0.9])
        def random(self):
            return next(self.values)
    class StableRng:
        def random(self):
            return 0.9
    assert solution.random_level(rng=FakeRng()) == 3
    assert solution.skip_search([[1, 2, 3], [2]], 2) is True
    assert solution.bottom_level([3, 1, 2]) == [1, 2, 3]
    skip_list = solution.SkipList(max_level=4, rng=StableRng())
    assert skip_list.insert(3) is True
    assert skip_list.insert(1) is True
    assert skip_list.insert(2) is True
    assert skip_list.contains(2) is True
    assert skip_list.delete(2) is True
    assert skip_list.contains(2) is False
    assert skip_list.to_list() == [1, 3]
''',
    "16_graphs": '''
def test_graphs(solution):
    assert solution.bfs({"a": ["b", "c"], "b": ["d"]}, "a") == ["a", "b", "c", "d"]
    assert solution.dfs({"a": ["b", "c"], "b": ["d"]}, "a") == ["a", "b", "d", "c"]
    weighted = {"a": [("b", 2), ("c", 5)], "b": [("c", 1)]}
    assert solution.dijkstra(weighted, "a") == {"a": 0, "b": 2, "c": 3}
    undirected = {
        "a": [("b", 1), ("c", 4)],
        "b": [("a", 1), ("c", 2)],
        "c": [("a", 4), ("b", 2)],
    }
    assert solution.prim_mst(undirected, "a")[0] == 3
    assert solution.topological_sort({"plan": ["build"], "build": ["test"], "test": []}) == ["plan", "build", "test"]
''',
    "17_sorting_algorithms": '''
def test_sorting(solution):
    arr = [5, 2, 9, 1, 5, 6]
    assert solution.merge_sort(arr) == [1, 2, 5, 5, 6, 9]
    assert solution.quick_sort(arr) == [1, 2, 5, 5, 6, 9]
''',
    "18_greedy_dynamic_programming": '''
def test_greedy_dp(solution):
    items = [(60, 10), (100, 20), (120, 30)]
    assert solution.fractional_knapsack(items, 50) == 240.0
    coins = [1, 2, 5]
    assert solution.coin_change(coins, 11) == 3
    assert solution.coin_change([2], 3) == -1
''',
    "19_disjoint_set_union": '''
def test_dsu_kruskal(solution):
    dsu = solution.DSU(["a", "b", "c"])
    assert dsu.union("a", "b") is True
    assert dsu.union("a", "b") is False
    assert dsu.find("a") == dsu.find("b")
    assert dsu.find("a") != dsu.find("c")
    
    vertices = ["a", "b", "c", "d"]
    edges = [
        ("a", "b", 1),
        ("b", "c", 3),
        ("a", "c", 4),
        ("c", "d", 2),
    ]
    weight, mst = solution.kruskal_mst(vertices, edges)
    assert weight == 6
    assert len(mst) == 3
''',
    "20_capstone_tradeoffs": '''
def test_tradeoffs(solution):
    assert solution.recommend_structure({"prefix_queries": True}) == "trie"
    assert solution.recommend_structure({"approximate_membership": True}) == "bloom_filter"
    assert solution.recommend_structure({}) == "hash_table"
    assert solution.amortized_append_cost(4, [4]) == 2
''',
}


# Pilot set: real step-by-step visualizations for the Visualize tab, one per underlying
# shape (array, chain, stack/queue, tree, buckets). Each entry is the raw source for two
# @app.cell blocks: a setup cell (trace function + sample data + slider) and a render cell
# that ends by defining `visualize_tab`. Non-piloted modules fall back to a placeholder in
# notebook() below — same tab shell, easy to fill in later by adding an entry here.
VISUALIZE = {
    "02_binary_search": '''
@app.cell
def _(mo):
    def _trace_binary_search(values, target):
        steps = []
        low, high = 0, len(values) - 1
        while low <= high:
            mid = (low + high) // 2
            if values[mid] == target:
                steps.append({"low": low, "high": high, "mid": mid, "note": f"found {target} at index {mid}"})
                break
            if values[mid] < target:
                steps.append({"low": low, "high": high, "mid": mid, "note": f"{values[mid]} < {target}, search right half"})
                low = mid + 1
            else:
                steps.append({"low": low, "high": high, "mid": mid, "note": f"{values[mid]} > {target}, search left half"})
                high = mid - 1
        else:
            steps.append({"low": low, "high": high, "mid": None, "note": f"{target} not found"})
        return steps

    sample_values = [1, 3, 5, 7, 9, 11, 13]
    target = 11
    steps = _trace_binary_search(sample_values, target)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return sample_values, steps, step_slider


@app.cell
def _(mo, sample_values, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    highlights = [
        (current[key], label)
        for key, label in (("low", "low"), ("mid", "mid"), ("high", "high"))
        if current[key] is not None
    ]
    visualize_tab = mo.vstack([step_slider, render_sequence(sample_values, highlights), mo.md(current["note"])])
    return (visualize_tab,)
''',
    "04_linked_lists": '''
@app.cell
def _(mo):
    def _trace_traversal(values):
        steps = []
        for index in range(len(values)):
            steps.append({"current": index, "note": f"current -> node holding {values[index]!r}"})
        steps.append({"current": None, "note": "current -> None (end of list)"})
        return steps

    sample_values = ["a", "b", "c", "d"]
    steps = _trace_traversal(sample_values)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return sample_values, steps, step_slider


@app.cell
def _(mo, sample_values, steps, step_slider):
    from shared.viz import render_linked_chain

    current = steps[step_slider.value]
    pointers = [(current["current"], "current")] if current["current"] is not None else []
    visualize_tab = mo.vstack([step_slider, render_linked_chain(sample_values, pointers), mo.md(current["note"])])
    return (visualize_tab,)
''',
    "05_stacks_and_queues": '''
@app.cell
def _(mo):
    def _trace_stack_ops(ops):
        steps = []
        stack = []
        for op, value in ops:
            if op == "push":
                stack.append(value)
                note = f"push({value})"
            else:
                popped = stack.pop()
                note = f"pop() -> {popped}"
            steps.append({"items": list(stack), "note": note})
        return steps

    sample_ops = [("push", 1), ("push", 2), ("push", 3), ("pop", None), ("push", 4)]
    steps = _trace_stack_ops(sample_ops)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_stack_or_queue

    current = steps[step_slider.value]
    top_index = len(current["items"]) - 1 if current["items"] else None
    visualize_tab = mo.vstack([
        step_slider,
        render_stack_or_queue(current["items"], highlight_index=top_index, highlight_label="top"),
        mo.md(current["note"]),
    ])
    return (visualize_tab,)
''',
    "06_binary_search_trees": '''
@app.cell
def _(mo):
    def _bst_insert(node, key):
        if node is None:
            return {"value": key, "left": None, "right": None}
        if key < node["value"]:
            node["left"] = _bst_insert(node["left"], key)
        else:
            node["right"] = _bst_insert(node["right"], key)
        return node

    def _to_render_tree(node):
        if node is None:
            return None
        children = [c for c in (_to_render_tree(node["left"]), _to_render_tree(node["right"])) if c is not None]
        return {"value": node["value"], "children": children}

    def _trace_bst_search(keys, target):
        root = None
        for key in keys:
            root = _bst_insert(root, key)
        steps = []
        visited = []
        node = root
        while node is not None:
            visited.append(node["value"])
            if target == node["value"]:
                steps.append({"visited": list(visited), "note": f"found {target}"})
                break
            if target < node["value"]:
                steps.append({"visited": list(visited), "note": f"{target} < {node['value']}, go left"})
                node = node["left"]
            else:
                steps.append({"visited": list(visited), "note": f"{target} > {node['value']}, go right"})
                node = node["right"]
        else:
            steps.append({"visited": list(visited), "note": f"{target} not found"})
        return root, steps

    sample_keys = [5, 3, 7, 2, 4, 6, 8]
    target = 6
    root, steps = _trace_bst_search(sample_keys, target)
    render_root = _to_render_tree(root)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return render_root, steps, step_slider


@app.cell
def _(mo, render_root, steps, step_slider):
    from shared.viz import render_tree

    current = steps[step_slider.value]
    visualize_tab = mo.vstack([
        step_slider,
        render_tree(render_root, set(current["visited"])),
        mo.md(current["note"]),
    ])
    return (visualize_tab,)
''',
    "11_hash_tables": '''
@app.cell
def _(mo):
    def _trace_hash_inserts(items, capacity):
        buckets = [[] for _ in range(capacity)]
        steps = []
        for key, value in items:
            index = hash(key) % capacity
            bucket = buckets[index]
            for i, (existing_key, _existing_value) in enumerate(bucket):
                if existing_key == key:
                    bucket[i] = (key, value)
                    break
            else:
                bucket.append((key, value))
            steps.append({
                "buckets": [list(b) for b in buckets],
                "index": index,
                "note": f"set({key!r}, {value}) -> bucket[{index}]",
            })
        return steps

    sample_items = [("a", 1), ("b", 2), ("c", 3), ("d", 4), ("e", 5)]
    capacity = 5
    steps = _trace_hash_inserts(sample_items, capacity)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_buckets

    current = steps[step_slider.value]
    visualize_tab = mo.vstack([
        step_slider,
        render_buckets(current["buckets"], highlight_index=current["index"]),
        mo.md(current["note"]),
    ])
    return (visualize_tab,)
''',
    "16_graphs": '''
@app.cell
def _(mo):
    def _trace_bfs(graph, start):
        from collections import deque

        parent = {start: None}
        order = [start]
        frontier = deque([start])
        steps = [{"visited": list(order), "note": f"start at {start!r}"}]
        while frontier:
            node = frontier.popleft()
            for neighbor in graph.get(node, []):
                if neighbor not in parent:
                    parent[neighbor] = node
                    order.append(neighbor)
                    frontier.append(neighbor)
                    steps.append({"visited": list(order), "note": f"discover {neighbor!r} from {node!r}"})
        return parent, steps

    def _parent_to_tree(parent, root):
        children_map = {}
        for node, node_parent in parent.items():
            if node_parent is not None:
                children_map.setdefault(node_parent, []).append(node)

        def build_node(node):
            return {"value": node, "children": [build_node(child) for child in children_map.get(node, [])]}

        return build_node(root)

    sample_graph = {"a": ["b", "c"], "b": ["a", "d"], "c": ["a", "d"], "d": ["b", "c", "e"], "e": ["d"]}
    start = "a"
    parent, steps = _trace_bfs(sample_graph, start)
    render_root = _parent_to_tree(parent, start)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return render_root, steps, step_slider


@app.cell
def _(mo, render_root, steps, step_slider):
    from shared.viz import render_tree

    current = steps[step_slider.value]
    visualize_tab = mo.vstack([
        step_slider,
        render_tree(render_root, set(current["visited"])),
        mo.md("BFS discovery tree so far -- " + current["note"]),
    ])
    return (visualize_tab,)
''',
    "00_big_o_and_measurement": '''
@app.cell
def _(mo):
    def _trace_linear_contains(values, target):
        steps = []
        comparisons = 0
        for index, value in enumerate(values):
            comparisons += 1
            if value == target:
                steps.append({"index": index, "comparisons": comparisons, "note": f"comparisons={comparisons}: values[{index}]={value} == {target}, found"})
                return steps
            steps.append({"index": index, "comparisons": comparisons, "note": f"comparisons={comparisons}: values[{index}]={value} != {target}, keep scanning"})
        steps.append({"index": None, "comparisons": comparisons, "note": f"comparisons={comparisons}: {target} not found"})
        return steps

    sample_values = [4, 8, 15, 16, 23, 42]
    target = 23
    steps = _trace_linear_contains(sample_values, target)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return sample_values, steps, step_slider


@app.cell
def _(mo, sample_values, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    highlights = [(current["index"], "checking")] if current["index"] is not None else []
    visualize_tab = mo.vstack([step_slider, render_sequence(sample_values, highlights), mo.md(current["note"])])
    return (visualize_tab,)
''',
    "01_memory_arrays_strings": '''
@app.cell
def _(mo):
    def _trace_insertion_sort(values):
        steps = []
        result = list(values)
        steps.append({"values": list(result), "placing": None, "note": f"start: {result}"})
        for i in range(1, len(result)):
            current = result[i]
            j = i - 1
            while j >= 0 and result[j] > current:
                result[j + 1] = result[j]
                j -= 1
            result[j + 1] = current
            steps.append({"values": list(result), "placing": j + 1, "note": f"placed {current} at index {j + 1}"})
        return steps

    sample_values = [5, 2, 4, 1]
    steps = _trace_insertion_sort(sample_values)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    highlights = [(current["placing"], "placed")] if current["placing"] is not None else []
    visualize_tab = mo.vstack([step_slider, render_sequence(current["values"], highlights), mo.md(current["note"])])
    return (visualize_tab,)
''',
    "03_recursion_and_invariants": '''
@app.cell
def _(mo):
    def _trace_factorial(n):
        steps = []
        stack = []

        def factorial(k):
            stack.append(f"factorial({k})")
            steps.append({"items": list(stack), "note": f"call factorial({k})"})
            if k in (0, 1):
                result = 1
            else:
                result = k * factorial(k - 1)
            steps.append({"items": list(stack), "note": f"factorial({k}) -> {result}"})
            stack.pop()
            return result

        factorial(n)
        return steps

    n = 4
    steps = _trace_factorial(n)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_stack_or_queue

    current = steps[step_slider.value]
    top_index = len(current["items"]) - 1 if current["items"] else None
    visualize_tab = mo.vstack([
        step_slider,
        render_stack_or_queue(current["items"], highlight_index=top_index, highlight_label="active call"),
        mo.md(current["note"]),
    ])
    return (visualize_tab,)
''',
    "07_tries": '''
@app.cell
def _(mo):
    def _build_trie(words):
        root = {"children": {}, "is_word": False}
        for word in words:
            node = root
            for char in word:
                node = node["children"].setdefault(char, {"children": {}, "is_word": False})
            node["is_word"] = True
        return root

    def _to_render_tree(node, label="root"):
        return {
            "value": label,
            "children": [_to_render_tree(child, char) for char, child in sorted(node["children"].items())],
        }

    def _trace_trie_search(words, target):
        root = _build_trie(words)
        steps = []
        node = root
        visited = ["root"]
        steps.append({"visited": list(visited), "note": f"start search for {target!r} at root"})
        for char in target:
            if char not in node["children"]:
                steps.append({"visited": list(visited), "note": f"{char!r} not found, search fails"})
                return root, steps
            node = node["children"][char]
            visited.append(char)
            steps.append({"visited": list(visited), "note": f"follow {char!r}"})
        steps.append({"visited": list(visited), "note": f"end of {target!r}: is_word={node['is_word']}"})
        return root, steps

    words = ["cat", "car", "dog"]
    target = "car"
    root, steps = _trace_trie_search(words, target)
    render_root = _to_render_tree(root)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return render_root, steps, step_slider


@app.cell
def _(mo, render_root, steps, step_slider):
    from shared.viz import render_tree

    current = steps[step_slider.value]
    visualize_tab = mo.vstack([
        step_slider,
        render_tree(render_root, set(current["visited"])),
        mo.md(current["note"]),
    ])
    return (visualize_tab,)
''',
    "08_heaps_priority_queues": '''
@app.cell
def _(mo):
    def _trace_sift_up(initial, value):
        heap = list(initial)
        steps = []
        heap.append(value)
        idx = len(heap) - 1
        parent = (idx - 1) // 2
        steps.append({"heap": list(heap), "current": idx, "parent": parent, "note": f"insert {value} at index {idx}, parent is index {parent} ({heap[parent]})"})
        while idx > 0 and heap[idx] < heap[parent]:
            heap[idx], heap[parent] = heap[parent], heap[idx]
            steps.append({"heap": list(heap), "current": parent, "parent": None, "note": f"{value} < parent, swap up to index {parent}"})
            idx = parent
            parent = (idx - 1) // 2
            if idx > 0:
                steps.append({"heap": list(heap), "current": idx, "parent": parent, "note": f"compare {value} to parent index {parent} ({heap[parent]})"})
        steps.append({"heap": list(heap), "current": idx, "parent": None, "note": f"sift-up complete, {value} settled at index {idx}"})
        return steps

    initial_heap = [1, 3, 2, 7, 4]
    value = 0
    steps = _trace_sift_up(initial_heap, value)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    highlights = [(current["current"], "current")]
    if current["parent"] is not None:
        highlights.append((current["parent"], "parent"))
    visualize_tab = mo.vstack([step_slider, render_sequence(current["heap"], highlights), mo.md(current["note"])])
    return (visualize_tab,)
''',
    "09_grids_spatial_search": '''
@app.cell
def _(mo):
    def _trace_build_grid(points, cell_size, query):
        from math import floor

        def grid_cell(point):
            return (floor(point[0] / cell_size), floor(point[1] / cell_size))

        grid = {}
        steps = []
        for i, point in enumerate(points):
            cell = grid_cell(point)
            grid.setdefault(cell, []).append((f"p{i}", point))
            cells_sorted = sorted(grid.keys())
            buckets = [grid[c] for c in cells_sorted]
            highlight_index = cells_sorted.index(cell)
            steps.append({"buckets": buckets, "index": highlight_index, "note": f"insert p{i}={point} into cell {cell}"})

        q_cell = grid_cell(query)
        cells_sorted = sorted(grid.keys())
        buckets = [grid[c] for c in cells_sorted]
        q_index = cells_sorted.index(q_cell) if q_cell in grid else None
        occupancy = "(occupied)" if q_index is not None else "(empty, scan neighbor cells)"
        steps.append({"buckets": buckets, "index": q_index, "note": f"query {query} -> cell {q_cell} {occupancy}"})
        return steps

    sample_points = [(0, 0), (1, 1), (5, 5), (6, 4), (2, 8)]
    cell_size = 3
    query = (1, 2)
    steps = _trace_build_grid(sample_points, cell_size, query)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_buckets

    current = steps[step_slider.value]
    visualize_tab = mo.vstack([
        step_slider,
        render_buckets(current["buckets"], highlight_index=current["index"]),
        mo.md(current["note"]),
    ])
    return (visualize_tab,)
''',
    "10_spatial_trees": '''
@app.cell
def _(mo):
    def _kd_tree(points, depth=0):
        if not points:
            return None
        axis = depth % len(points[0])
        ordered = sorted(points, key=lambda point: point[axis])
        mid = len(ordered) // 2
        return {
            "point": ordered[mid],
            "axis": axis,
            "left": _kd_tree(ordered[:mid], depth + 1),
            "right": _kd_tree(ordered[mid + 1:], depth + 1),
        }

    def _to_render_tree(node):
        if node is None:
            return None
        children = [c for c in (_to_render_tree(node["left"]), _to_render_tree(node["right"])) if c is not None]
        return {"value": str(node["point"]), "children": children}

    def _nearest_in_tree_traced(tree, query, best, visited, steps):
        from math import dist

        if tree is None:
            return best
        point = tree["point"]
        visited.append(str(point))
        if best is None or dist(point, query) < dist(best, query):
            best = point
            steps.append({"visited": list(visited), "note": f"visit {point}, new best {best}"})
        else:
            steps.append({"visited": list(visited), "note": f"visit {point}, best stays {best}"})
        axis = tree["axis"]
        first, second = ("left", "right") if query[axis] < point[axis] else ("right", "left")
        best = _nearest_in_tree_traced(tree[first], query, best, visited, steps)
        if abs(query[axis] - point[axis]) < dist(best, query):
            best = _nearest_in_tree_traced(tree[second], query, best, visited, steps)
        return best

    def _trace_nearest(points, query):
        tree = _kd_tree(points)
        render_root = _to_render_tree(tree)
        visited, steps = [], []
        _nearest_in_tree_traced(tree, query, None, visited, steps)
        return render_root, steps

    sample_points = [(2, 3), (5, 4), (9, 6), (4, 7), (8, 1), (7, 2)]
    query = (9, 2)
    render_root, steps = _trace_nearest(sample_points, query)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return render_root, steps, step_slider


@app.cell
def _(mo, render_root, steps, step_slider):
    from shared.viz import render_tree

    current = steps[step_slider.value]
    visualize_tab = mo.vstack([
        step_slider,
        render_tree(render_root, set(current["visited"])),
        mo.md(current["note"]),
    ])
    return (visualize_tab,)
''',
    "12_caches": '''
@app.cell
def _(mo):
    def _trace_lru_ops(capacity, ops):
        from collections import OrderedDict

        items = OrderedDict()
        steps = []
        for op, key, *rest in ops:
            if op == "put":
                value = rest[0]
                if key in items:
                    items.move_to_end(key)
                items[key] = value
                evicted = None
                if len(items) > capacity:
                    evicted = items.popitem(last=False)
                note = f"put({key!r}, {value}) -> MRU"
                if evicted:
                    note += f", evicted {evicted[0]!r}"
            else:
                if key not in items:
                    note = f"get({key!r}) -> miss (None)"
                else:
                    items.move_to_end(key)
                    note = f"get({key!r}) -> {items[key]}, moved to MRU"
            entries = [f"{k}={v}" for k, v in items.items()]
            steps.append({"entries": entries, "note": note})
        return steps

    capacity = 2
    sample_ops = [("put", "a", 1), ("put", "b", 2), ("get", "a"), ("put", "c", 3), ("get", "b")]
    steps = _trace_lru_ops(capacity, sample_ops)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_stack_or_queue

    current = steps[step_slider.value]
    mru_index = len(current["entries"]) - 1 if current["entries"] else None
    visualize_tab = mo.vstack([
        step_slider,
        render_stack_or_queue(current["entries"], highlight_index=mru_index, highlight_label="MRU"),
        mo.md(current["note"]),
    ])
    return (visualize_tab,)
''',
    "13_b_trees": '''
@app.cell
def _(mo):
    class _BTreeNode:
        def __init__(self, leaf=True):
            self.leaf = leaf
            self.keys = []
            self.children = []

    def _to_render_tree(node):
        label = ",".join(str(k) for k in node.keys)
        return {"value": label, "children": [_to_render_tree(c) for c in node.children]}

    def _split_child(parent, child_index, minimum_degree):
        degree = minimum_degree
        child = parent.children[child_index]
        sibling = _BTreeNode(leaf=child.leaf)
        median = child.keys[degree - 1]
        sibling.keys = child.keys[degree:]
        child.keys = child.keys[: degree - 1]
        if not child.leaf:
            sibling.children = child.children[degree:]
            child.children = child.children[:degree]
        parent.keys.insert(child_index, median)
        parent.children.insert(child_index + 1, sibling)

    def _insert_non_full(node, key, minimum_degree):
        index = len(node.keys) - 1
        if node.leaf:
            node.keys.append(None)
            while index >= 0 and key < node.keys[index]:
                node.keys[index + 1] = node.keys[index]
                index -= 1
            if index >= 0 and node.keys[index] == key:
                node.keys.pop()
                return
            node.keys[index + 1] = key
            return
        while index >= 0 and key < node.keys[index]:
            index -= 1
        if index >= 0 and node.keys[index] == key:
            return
        index += 1
        if len(node.children[index].keys) == 2 * minimum_degree - 1:
            _split_child(node, index, minimum_degree)
            if key > node.keys[index]:
                index += 1
            elif key == node.keys[index]:
                return
        _insert_non_full(node.children[index], key, minimum_degree)

    def _trace_btree_inserts(keys, minimum_degree):
        root = _BTreeNode()
        steps = []
        max_keys = 2 * minimum_degree - 1
        for key in keys:
            if len(root.keys) == max_keys:
                new_root = _BTreeNode(leaf=False)
                new_root.children = [root]
                root = new_root
                _split_child(root, 0, minimum_degree)
                steps.append({"tree": _to_render_tree(root), "note": f"root was full, split before inserting {key}"})
            _insert_non_full(root, key, minimum_degree)
            steps.append({"tree": _to_render_tree(root), "note": f"inserted {key}"})
        return steps

    sample_keys = [10, 20, 5, 6, 12, 30, 7, 17]
    minimum_degree = 2
    steps = _trace_btree_inserts(sample_keys, minimum_degree)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_tree

    current = steps[step_slider.value]
    visualize_tab = mo.vstack([step_slider, render_tree(current["tree"], set()), mo.md(current["note"])])
    return (visualize_tab,)
''',
    "14_bloom_filters": '''
@app.cell
def _(mo):
    def _trace_bloom_add(size, hash_count, items):
        bits = [False] * size
        steps = []

        def indexes(item):
            text = str(item)
            for seed in range(hash_count):
                yield hash((seed, text)) % size

        for item in items:
            idxs = list(indexes(item))
            for idx in idxs:
                bits[idx] = True
            steps.append({
                "bits": [int(b) for b in bits],
                "set_indexes": idxs,
                "note": f"add({item!r}) sets bits {idxs}",
            })
        return steps

    size = 16
    hash_count = 3
    sample_items = ["cat", "dog", "fish"]
    steps = _trace_bloom_add(size, hash_count, sample_items)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    highlights = [(idx, "set") for idx in current["set_indexes"]]
    visualize_tab = mo.vstack([step_slider, render_sequence(current["bits"], highlights), mo.md(current["note"])])
    return (visualize_tab,)
''',
    "15_skip_lists": '''
@app.cell
def _(mo):
    def _trace_skip_search(levels, target):
        steps = []
        for level_index in range(len(levels) - 1, -1, -1):
            level = levels[level_index]
            for idx, value in enumerate(level):
                if value == target:
                    steps.append({"level_index": level_index, "level": list(level), "idx": idx, "note": f"level {level_index}: {value} == {target}, found"})
                    return steps
                if value > target:
                    steps.append({"level_index": level_index, "level": list(level), "idx": idx, "note": f"level {level_index}: {value} > {target}, drop down"})
                    break
            else:
                last_idx = len(level) - 1 if level else None
                steps.append({"level_index": level_index, "level": list(level), "idx": last_idx, "note": f"level {level_index}: reached end of level, drop down"})
        return steps

    sample_levels = [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 4, 7, 10], [1, 10]]
    target = 6
    steps = _trace_skip_search(sample_levels, target)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    highlights = [(current["idx"], "current")] if current["idx"] is not None else []
    visualize_tab = mo.vstack([step_slider, render_sequence(current["level"], highlights), mo.md(current["note"])])
    return (visualize_tab,)
''',
    "17_sorting_algorithms": '''
@app.cell
def _(mo):
    def _trace_quick_sort(values):
        steps = []
        arr = list(values)
        steps.append({"arr": list(arr), "pivot": None, "i": None, "j": None, "note": f"start: {arr}"})

        def partition(low, high):
            pivot = arr[high]
            i = low - 1
            steps.append({"arr": list(arr), "pivot": high, "i": i, "j": None, "note": f"partition[{low}:{high}], pivot={pivot}"})
            for j in range(low, high):
                if arr[j] <= pivot:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]
                    steps.append({"arr": list(arr), "pivot": high, "i": i, "j": j, "note": f"{arr[i]} <= pivot {pivot}, swap into i={i}"})
                else:
                    steps.append({"arr": list(arr), "pivot": high, "i": i, "j": j, "note": f"arr[j={j}]={arr[j]} > pivot {pivot}, no swap"})
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            steps.append({"arr": list(arr), "pivot": i + 1, "i": i + 1, "j": None, "note": f"place pivot {pivot} at index {i + 1}"})
            return i + 1

        def quick_sort_rec(low, high):
            if low < high:
                p = partition(low, high)
                quick_sort_rec(low, p - 1)
                quick_sort_rec(p + 1, high)

        quick_sort_rec(0, len(arr) - 1)
        steps.append({"arr": list(arr), "pivot": None, "i": None, "j": None, "note": f"sorted: {arr}"})
        return steps

    sample_values = [5, 2, 9, 1, 5, 6]
    steps = _trace_quick_sort(sample_values)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    highlights = []
    if current["pivot"] is not None:
        highlights.append((current["pivot"], "pivot"))
    if current["i"] is not None:
        highlights.append((current["i"], "i"))
    if current["j"] is not None:
        highlights.append((current["j"], "j"))
    visualize_tab = mo.vstack([step_slider, render_sequence(current["arr"], highlights), mo.md(current["note"])])
    return (visualize_tab,)
''',
    "18_greedy_dynamic_programming": '''
@app.cell
def _(mo):
    def _trace_coin_change(coins, amount):
        steps = []
        dp = [float("inf")] * (amount + 1)
        dp[0] = 0

        def fmt(row):
            return ["-" if v == float("inf") else v for v in row]

        steps.append({"dp": fmt(dp), "i": None, "note": "init dp[0]=0, rest -"})
        for coin in coins:
            for i in range(coin, amount + 1):
                if dp[i - coin] + 1 < dp[i]:
                    dp[i] = dp[i - coin] + 1
                    steps.append({"dp": fmt(dp), "i": i, "note": f"coin={coin}: dp[{i}] = dp[{i - coin}]+1 = {dp[i]}"})
                else:
                    steps.append({"dp": fmt(dp), "i": i, "note": f"coin={coin}: dp[{i}] unchanged ({fmt(dp)[i]})"})
        return steps

    coins = [1, 2, 5]
    amount = 8
    steps = _trace_coin_change(coins, amount)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    highlights = [(current["i"], "checking")] if current["i"] is not None else []
    visualize_tab = mo.vstack([step_slider, render_sequence(current["dp"], highlights), mo.md(current["note"])])
    return (visualize_tab,)
''',
    "19_disjoint_set_union": '''
@app.cell
def _(mo):
    class _DSU:
        def __init__(self, elements):
            self.parent = {el: el for el in elements}
            self.rank = {el: 0 for el in elements}

        def find(self, x):
            if self.parent[x] != x:
                self.parent[x] = self.find(self.parent[x])
            return self.parent[x]

        def union(self, x, y):
            root_x = self.find(x)
            root_y = self.find(y)
            if root_x == root_y:
                return False
            if self.rank[root_x] < self.rank[root_y]:
                self.parent[root_x] = root_y
            elif self.rank[root_x] > self.rank[root_y]:
                self.parent[root_y] = root_x
            else:
                self.parent[root_y] = root_x
                self.rank[root_x] += 1
            return True

    def _to_forest_tree(dsu, elements):
        children_map = {}
        roots = []
        for el in elements:
            parent = dsu.parent[el]
            if parent == el:
                roots.append(el)
            else:
                children_map.setdefault(parent, []).append(el)

        def build(node):
            return {"value": str(node), "children": [build(c) for c in children_map.get(node, [])]}

        return {"value": "forest", "children": [build(r) for r in roots]}

    def _trace_dsu_unions(elements, pairs):
        dsu = _DSU(elements)
        steps = [{"tree": _to_forest_tree(dsu, elements), "note": "initial: each element is its own set"}]
        for x, y in pairs:
            merged = dsu.union(x, y)
            note = f"union({x!r}, {y!r}) -> merged" if merged else f"union({x!r}, {y!r}) -> already same set"
            steps.append({"tree": _to_forest_tree(dsu, elements), "note": note})
        return steps

    sample_elements = ["a", "b", "c", "d", "e"]
    sample_pairs = [("a", "b"), ("c", "d"), ("a", "c"), ("a", "e")]
    steps = _trace_dsu_unions(sample_elements, sample_pairs)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_tree

    current = steps[step_slider.value]
    visualize_tab = mo.vstack([step_slider, render_tree(current["tree"], set()), mo.md(current["note"])])
    return (visualize_tab,)
''',
    "20_capstone_tradeoffs": '''
@app.cell
def _(mo):
    def _trace_recommend_structure(workload):
        checks = []
        steps = []

        needs_order = workload.get("ordered_iteration", False)
        checks.append(f"ordered_iteration={needs_order}")
        steps.append({"checks": list(checks), "note": f"read ordered_iteration={needs_order}"})

        many_prefix_queries = workload.get("prefix_queries", False)
        checks.append(f"prefix_queries={many_prefix_queries}")
        steps.append({"checks": list(checks), "note": f"read prefix_queries={many_prefix_queries}"})

        bounded_capacity = workload.get("bounded_capacity", False)
        checks.append(f"bounded_capacity={bounded_capacity}")
        steps.append({"checks": list(checks), "note": f"read bounded_capacity={bounded_capacity}"})

        approximate_membership = workload.get("approximate_membership", False)
        checks.append(f"approximate_membership={approximate_membership}")
        steps.append({"checks": list(checks), "note": f"read approximate_membership={approximate_membership}"})

        if approximate_membership:
            result = "bloom_filter"
        elif many_prefix_queries:
            result = "trie"
        elif bounded_capacity:
            result = "lru_cache"
        elif needs_order:
            result = "binary_search_tree"
        else:
            result = "hash_table"
        checks.append(f"result={result}")
        steps.append({"checks": list(checks), "note": f"recommend_structure(...) -> {result!r}"})
        return steps

    sample_workload = {"prefix_queries": True}
    steps = _trace_recommend_structure(sample_workload)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    last_index = len(current["checks"]) - 1
    visualize_tab = mo.vstack([
        step_slider,
        render_sequence(current["checks"], [(last_index, "latest")]),
        mo.md(current["note"]),
    ])
    return (visualize_tab,)
''',
}


# Pilot set: real theory content for the Background tab, synced into
# module_readme(). Non-piloted modules fall back to a placeholder in both
# notebook() and module_readme() below -- same shell as VISUALIZE's fallback,
# trivial to fill in later by adding an entry here.
BACKGROUND = {
    "02_binary_search": '''
## What Problem Does This Solve?

Say you have a sorted list of a million numbers and need to know whether `482,193` is in it. A linear scan checks each element in order -- on average it looks at half the list, and in the worst case all of it. That's fine for a dozen items, but it does not scale. Binary search solves the same problem by throwing away half the remaining candidates on every comparison instead of one. It only works because the data is sorted -- that ordering is what lets you infer "the target can't possibly be on this side" from a single comparison.

## Core Idea

The invariant is: if the target exists, it lives inside `values[low:high+1]`. Each step looks at the midpoint. If it's too small, everything at or below `mid` can be discarded (`low = mid + 1`); if it's too large, everything at or above `mid` can be discarded (`high = mid - 1`). The search space shrinks by half every iteration, so it takes about `log2(n)` comparisons -- at most `ceil(log2(n)) + 1` -- to either find the target or prove it's absent. `lower_bound` uses the same halving idea but answers a different question: not "is it here?" but "where would it go?" -- the leftmost index where `target` could be inserted without breaking the order. That's why `lower_bound` keeps `low < high` (a half-open range) instead of `low <= high`. `lower_bound` also has a natural mirror, `upper_bound` (Python calls it `bisect_right`), which finds the insertion point *after* any existing copies of the target. The pair brackets every occurrence of a value: `upper_bound - lower_bound` counts duplicates, and the two indexes together answer range queries ("everything between X and Y") with just two O(log n) searches over a sorted array.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `linear_search` | O(n) worst/avg, O(1) best | O(1) |
| `binary_search` | O(log n) worst/avg, O(1) best (target at first mid) | O(1) |
| `lower_bound` | O(log n) always (no early exit) | O(1) |

Binary search's O(1) space is worth calling out: this implementation is iterative with two integer pointers, not a recursive tree of sub-slices. A recursive version that re-slices the list on every call (`values[:mid]`) would cost O(n) time per slice and O(log n) extra stack space -- a classic accidental-complexity trap.

## Where You'll See This in the Real World

`bisect_left`/`bisect_right` in Python's own `bisect` module implement exactly this pattern and are the standard way to keep a list sorted on insert. Database index lookups on a B-tree node (see `13_b_trees`) use binary search *within* each node to find the right child pointer. `git bisect` uses the same halving idea over commit history to find which commit introduced a bug. Autocomplete and spell-checkers binary-search sorted dictionaries; version-control and package systems binary-search sorted version lists to resolve ranges.

## Tradeoffs & Alternatives

Binary search needs sorted, random-access data -- it doesn't work on a linked list, because you can't jump to the middle in O(1) (see `04_linked_lists`). If your data changes constantly, keeping it sorted for every insert can cost more than the search saves; a hash table (`11_hash_tables`) gives O(1) average lookup with no ordering requirement at all, at the cost of losing "give me everything between X and Y" range queries, which sorted arrays and search trees support naturally. A binary search tree (`06_binary_search_trees`) gets you binary-search-like O(log n) lookup *while* supporting fast insert/delete, which a plain sorted array does not (inserting into a sorted array is O(n) because of the shift). At the other end of the scale, constant factors flip the comparison: for a handful of elements, a plain linear scan is often *faster* than binary search -- sequential memory access and predictable branches beat the arithmetic and jumping around -- which is why real implementations sometimes fall back to a linear scan once the remaining range is tiny.

## A Bit of History

Binary search on a sorted array is one of the oldest "obvious in hindsight, easy to get wrong" algorithms in computer science. Jon Bentley's *Programming Pearls* famously noted that most professional programmers who attempt it write a version with a bug. The most well-documented case is Joshua Bloch's 2006 Google Research blog post, which found that the standard `mid = (low + high) / 2` had been silently broken for years in Java's and other languages' standard libraries: with large enough fixed-width (32-bit) integers, `low + high` can overflow before the division happens. It's worth noting explicitly that this specific bug does not apply to the Python code in this module -- Python integers have arbitrary precision, so `(low + high) // 2` here cannot overflow the way a Java or C `int` can. The bug is a great historical lesson in fixed-width-integer arithmetic, not a defect in this implementation.
''',
    "11_hash_tables": '''
## What Problem Does This Solve?

Arrays give you O(1) access -- but only by numeric index. Real-world lookups are usually by name: a username, a filename, a product SKU. You want that same O(1) access, but keyed by arbitrary data. A hash table solves this by converting a key into an array index using a hash function, so "look up by key" becomes "look up by index" again. The alternative -- scanning a list of (key, value) pairs for a match -- is the linear search from `02_binary_search`, and it's the thing this structure exists to avoid.

## Core Idea

`hash(key) % capacity` maps any key to one of a fixed number of buckets. Because different keys can land in the same bucket (a collision), each bucket in this implementation is a small list of `(key, value)` pairs -- this strategy is called **separate chaining**. `set` and `get` scan only the one bucket the key hashes to, not the whole table, which is what keeps lookups fast on average. The other essential piece is the **load factor** (`size / capacity`): as more items get packed into the same number of buckets, chains get longer and performance degrades toward linear search. This implementation tracks that ratio and, once it crosses `load_factor_threshold` (0.75 by default), calls `_resize` to double the bucket count and rehash every existing entry into the new, larger table. That's the mechanism that keeps average chain length -- and therefore average lookup cost -- roughly constant as the table grows.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `get` / `set` / `contains` | O(1) average, O(n) worst case (all keys collide into one bucket) | O(1) per call |
| `_resize` | O(n) -- rehashes every entry into new buckets | O(n) extra during the copy |
| Overall table | -- | O(n) total for n entries |

The worst case for `get`/`set` is not just theoretical: it happens if the hash function distributes keys poorly (or an adversary crafts keys that all collide -- a real denial-of-service vector, which is why Python randomizes string hashing by default via `PYTHONHASHSEED`). That's what "a good hash function" means concretely: it spreads real-world keys uniformly across buckets, and small changes to a key (one character, one bit) produce wildly different hash values, so similar keys don't cluster into the same chains. The O(n) `_resize` cost is paid rarely -- it doubles capacity, so the total rehashing work across n inserts sums to O(n), making each individual `set` call **amortized** O(1) even though occasional calls are expensive. This is the same amortized-doubling idea used by Python's own `list.append`.

## Where You'll See This in the Real World

Python's `dict` and `set`, Java's `HashMap`, and JavaScript objects/`Map` are all hash tables under the hood (using open addressing rather than chaining in some cases, but the same hash-and-bucket idea). Database systems use hash indexes for equality lookups. Compilers use hash tables for symbol tables (mapping variable names to their storage location). Caches (see `12_caches`) are built on top of a hash table to get O(1) key lookup, with an extra layer of eviction bookkeeping.

## Tradeoffs & Alternatives

A hash table trades away order: iterating a hash table gives you no useful sequence, whereas a binary search tree (`06_binary_search_trees`) keeps keys sorted and supports range queries ("everything between A and M") that a hash table cannot answer without a full scan. B-trees (`13_b_trees`) make the same ordered-vs-hashed tradeoff at a larger scale -- that's exactly why database primary indexes are usually B-trees, not hash tables, when range queries matter. Compared to open-addressing hash tables (which store colliding entries in *other* slots in the same array instead of a side list), chaining like this implementation degrades more gracefully under high load factor and is simpler to implement correctly, at the cost of the extra list-node memory overhead per bucket. Open addressing has its own design axis: *where* to put a colliding entry. The simplest rule, linear probing, just tries the next slot, then the next -- fast and cache-friendly, but occupied slots tend to snowball into long contiguous runs ("primary clustering") that every nearby key must then walk. Quadratic probing and double hashing (using a second hash function to pick the step size) spread probes out to break up those clusters, at the cost of worse cache behavior per probe. CPython's own `dict` uses open addressing with a perturbation-based probe sequence for exactly this reason.

## A Bit of History

The general idea of hashing -- using a computed digest of a key to locate data quickly -- traces back to internal IBM research in the 1950s on associative memory and information retrieval, well before hash tables were common in mainstream programming languages. Precise attribution for "who invented the hash table" is genuinely disputed across textbooks, so it's fairer to say the technique matured gradually through the 1950s-60s rather than crediting a single inventor and date. Separate chaining and open addressing, the two main collision-resolution strategies, were both well-established by the time Donald Knuth's *The Art of Computer Programming, Volume 3* (1973) gave hashing its classic, thorough treatment.
''',
    "13_b_trees": '''
## What Problem Does This Solve?

Binary search trees (`06_binary_search_trees`) give O(log n) search, but each node stores exactly one key and has at most two children -- so the tree gets *tall*. On disk or over a network, every level of tree you descend can mean a separate, slow I/O operation (a disk seek is roughly a million times slower than a comparison in RAM). A B-tree solves this by letting each node hold *many* keys and have *many* children, so the same number of keys can be stored in a much shorter, "wider" tree. Fewer levels means fewer disk reads to find anything -- which is the entire reason B-trees exist.

## Core Idea

Every node can hold up to `2t - 1` keys and `2t` children, where `t` is the `minimum_degree` (here, `t = 2` by default, making this specifically a **2-3-4 tree**: every node has 2, 3, or 4 children, with 1 to 3 keys). Keys within a node are kept sorted, and a node's `i`-th child holds all keys strictly between key `i-1` and key `i`, preserving the same "left is smaller, right is bigger" ordering invariant as a BST, just spread across more than two branches. The trick that keeps the tree balanced without any rebalancing pass is **proactive splitting**: `insert` never descends into a full node. Before recursing into any child, `_insert_non_full` checks if that child already has the maximum `2t - 1` keys, and if so, `_split_child` splits it in two and promotes its median key up to the parent *first*. Because the check happens on the way down rather than after inserting and discovering a node is now too full, the tree only ever grows by adding a new root layer (when the root itself was full) -- it can never become unbalanced.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `contains` | O(log_t n) node descents, O(t) work per node to scan its keys | O(1) extra (this implementation's `_contains` recurses, so O(log_t n) call stack) |
| `insert` | O(log_t n) descents, each doing O(t) work to shift keys/children, plus possible O(t) splits per level | O(log_t n) recursion depth |
| `_split_child` | O(t) -- copies roughly half of a node's keys and children | O(t) per split |

The base of the logarithm matters here: with `minimum_degree=2`, `log_t n` is `log_2 n`, no better than a balanced BST in big-O terms -- the real-world win comes from a *larger* `t` in production databases (often tens to hundreds), which shrinks the height dramatically by fitting more keys per disk page, even though the asymptotic notation looks similar. The `t=2` default in this module is chosen for pedagogical clarity (it's easy to trace a 2-3-4 tree by hand), not for realistic disk performance. In production, `t` isn't picked abstractly at all: node size is chosen to fill exactly one disk page (typically 4-16 KB), because the disk hands over a whole page per read whether you use it or not -- so a node that fills the page gets the maximum number of keys per I/O for free. Note also that this module implements `contains` and `insert` but not deletion, and that omission is deliberate: B-tree deletion is the genuinely hard operation, requiring the inverse of proactive splitting (merging underfull siblings or redistributing keys between them on the way down) to maintain the minimum-occupancy invariant.

## Where You'll See This in the Real World

B-trees and their variant B+trees are the backbone of most relational database indexes -- MySQL's InnoDB, PostgreSQL, SQLite, and Oracle all use B-tree-family structures for primary and secondary indexes. What databases actually deploy is almost always the **B+tree** variant: interior nodes hold only keys (no values), so far more of them fit per page, and every value lives in the leaves, which are chained together left-to-right -- a range scan ("all orders between two dates") descends once and then just walks the leaf chain sequentially instead of re-traversing the tree. Filesystems use them too: NTFS, HFS+/APFS, and ext4's directory indexing (`htree`, a B-tree variant) all rely on the same wide, shallow-tree idea to minimize disk seeks when looking up a file by name.

## Tradeoffs & Alternatives

A binary search tree stores the same sorted-key invariant but with only two children per node, so it takes roughly `log_2 n` levels to store n keys -- for a billion rows, around 30 levels versus perhaps 5-6 for a B-tree with a large `t`. When each level is a disk read, that difference is the whole reason databases don't use plain BSTs (or even self-balancing ones like a red-black tree) for on-disk indexes. Compared to a hash table (`11_hash_tables`), a B-tree keeps keys in sorted order, so it supports range scans ("all orders between two dates") that a hash table cannot do efficiently -- the classic reason to pick one structure over the other is "do I need ordered range queries, or just point lookups?"

## A Bit of History

The B-tree was introduced by Rudolf Bayer and Edward M. McCreight in 1972, while both were at Boeing Research Labs, specifically to organize large indexes efficiently on disk. What the "B" stands for has never been definitively confirmed by the original authors -- "balanced," "Bayer," and "Boeing" have all been suggested -- so it's genuinely an open trivia question rather than a settled fact.
''',
    "16_graphs": '''
## What Problem Does This Solve?

Trees (`06_binary_search_trees`, `13_b_trees`) model strictly hierarchical relationships -- one parent, no cycles. Plenty of real relationships aren't hierarchical at all: cities connected by roads, web pages linked to each other, people connected by friendship, tasks that depend on other tasks. A graph -- nodes plus edges, with no restriction on how they connect -- is the general-purpose structure for "things connected to other things." This module covers the core question you can ask of a graph (how do I visit everything? what's the shortest/cheapest path? what's the minimum-cost way to connect everything? what order must I do these tasks in?) and one canonical algorithm for each.

## Core Idea

BFS and DFS both visit every reachable node exactly once, but in different orders, using different data structures to remember what's next: BFS uses a FIFO queue and explores level-by-level (all neighbors before any neighbor's neighbors), while this module's `dfs` uses recursion (which is really an implicit stack) and dives as deep as possible before backtracking. Dijkstra generalizes BFS to *weighted* edges: instead of "closest by hop count," it tracks the cheapest known distance to each node in a min-heap and always expands the currently-cheapest frontier node next, only ever updating a neighbor's distance if a cheaper path was just found (this implementation uses **lazy deletion** -- stale, superseded heap entries are just skipped when popped, via the `if distance != distances[node]: continue` check, rather than removed up front; pushing a duplicate entry is O(log n) while finding-and-updating an existing one in a plain binary heap is O(n), which is why this workaround beats decrease-key in Python -- see `08_heaps_priority_queues`). Prim's MST algorithm reuses that exact same lazy-heap machinery, but greedily grows a *single connected tree* by always adding the cheapest edge that reaches a new, unvisited node -- it answers "connect everyone as cheaply as possible," not "reach everyone as cheaply as possible from one start." Topological sort answers a different question entirely: given a directed graph of dependencies, is there a valid order to process everything? This implementation uses Kahn's algorithm -- repeatedly peel off nodes with no remaining incoming edges (in-degree 0) -- and if nodes remain stuck with unresolved dependencies at the end, that's proof the graph has a cycle, which is why it raises `ValueError`. (An equally standard alternative runs DFS and emits each node as its recursion finishes; reversing that finish order is also a valid topological sort.) One more choice worth noticing: everything here represents the graph as an **adjacency list** -- a dict mapping each node to its neighbors -- which costs O(V + E) space and makes "iterate my neighbors" cheap. The alternative, an adjacency *matrix* (a V x V grid of booleans or weights), answers "is there an edge between u and v?" in O(1) but costs O(V^2) space regardless of how few edges exist, which is why adjacency lists win for the sparse graphs most real workloads produce.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `bfs` | O(V + E) | O(V) for the seen set and queue |
| `dfs` | O(V + E) | O(V) for the seen set, plus O(V) recursion depth in the worst case (a long chain) |
| `dijkstra` | O((V + E) log V) with the lazy-deletion binary heap | O(V + E) for distances and heap entries |
| `prim_mst` | O(E log V) with the lazy-deletion binary heap | O(V + E) |
| `topological_sort` | O(V + E) | O(V) for the in-degree map and queue |

`V` is the number of nodes and `E` the number of edges. The `log V` factor in Dijkstra and Prim comes from the heap push/pop; strictly, lazy deletion can leave up to E stale entries in the heap, making the bound O(E log E) -- but since E <= V^2, `log E <= 2 log V`, so the two forms differ only by a constant factor. Both algorithms also assume non-negative edge weights. Dijkstra is simply incorrect on graphs with negative weights, and the *reason* is worth internalizing: its greedy strategy finalizes a node's distance the moment that node is the cheapest thing on the frontier, on the logic that any other route to it must pass through a frontier node that's already more expensive. A negative edge breaks that logic -- a path that looks more expensive now could get cheaper later -- so the "finalized" distance can be wrong. Handling negative weights requires Bellman-Ford instead, which isn't in this curriculum. The recursive `dfs` here has a real, practical caveat beyond big-O: Python's default recursion limit (1000 frames) means `dfs` on a graph with a long path can hit `RecursionError` well before it hits any asymptotic wall.

## Where You'll See This in the Real World

BFS finds shortest paths in unweighted graphs -- social network "degrees of separation," and puzzle solvers that treat game states as graph nodes. Dijkstra's algorithm is the basis for road-network routing in mapping software, and for link-state routing protocols like OSPF, which compute shortest paths across a network of routers. Prim's and Kruskal's MST algorithms (see `19_disjoint_set_union` for Kruskal, built on union-find) are used in network design -- laying cable or pipe to connect a set of locations at minimum total cost. Topological sort is what build systems (`make`, task runners like `dbt`), package managers resolving install order, and spreadsheet formula-recalculation engines use to decide a valid execution order from a dependency graph.

## Tradeoffs & Alternatives

Dijkstra and Prim look almost identical in this code -- both are "greedily grow from a lazy min-heap frontier" -- but they answer different questions: Dijkstra tracks *distance from one source to every node*, Prim tracks *cheapest way to connect every node into one tree*, and swapping one algorithm's logic for the other's question gives a wrong answer even though the code shape is so similar. For MST specifically, Prim (heap-based, grows one tree) and Kruskal (sort all edges, use union-find from `19_disjoint_set_union` to avoid cycles) are both correct and both O(E log V)-ish; Prim tends to win on dense graphs, Kruskal on sparse ones, mostly because Kruskal's up-front edge sort dominates its cost. For unweighted shortest paths, BFS alone is simpler and cheaper than reaching for Dijkstra with all edge weights set to 1 -- don't pay for a heap you don't need.

## A Bit of History

Dijkstra's algorithm was conceived by Edsger W. Dijkstra in 1956 and published in 1959 in "A Note on Two Problems in Connexion with Graphs" -- by his own later account, he designed it in about twenty minutes on a cafe terrace, without paper, as a demonstration of what a computer could usefully compute. Prim's algorithm is usually dated to Robert C. Prim's 1957 paper, though the same method was described earlier by Vojtech Jarnik in 1930, so some sources call it the Jarnik-Prim algorithm. Kahn's algorithm for topological sorting is attributed to Arthur B. Kahn's 1962 paper. BFS and DFS as formal traversal strategies were established as graph theory matured through the mid-20th century; DFS in particular has informal roots stretching back to 19th-century systematic maze-solving techniques (commonly associated with Tremaux), so treat "who invented DFS" as a much softer claim than the other, more precisely dated algorithms here.
''',
    "00_big_o_and_measurement": '''
## What Problem Does This Solve?

"Is this fast?" is a meaningless question without a second half: fast for what input size? A function that takes 3 milliseconds on 10 items and 3 seconds on 10,000 items is not simply "fast" or "slow" -- it has a *growth rate*, and that rate is what determines whether it survives contact with real-world data. Big O notation solves the problem of comparing algorithms independent of any particular machine, language, or input size, by describing how the *number of operations* scales as the input grows. This module also draws a line between counting operations on paper and actually timing code, because the two don't always agree in the ways beginners expect.

## Core Idea

`constant_lookup` does the same fixed amount of work no matter how large `values` is -- one bounds check, one index -- so it's O(1). `linear_contains` may have to inspect every element before concluding the target isn't there, so its cost grows directly with `len(values)`: O(n). `count_operations_for_nested_loop` is the more subtle case: the inner loop runs `i + 1` times for each `i` from `0` to `n - 1`, so the total number of `count += 1` calls is `1 + 2 + ... + n`, the classic triangular sum `n(n+1)/2`. The `n^2` term dominates as `n` grows, which is why this is O(n^2) even though no line of code literally says "square this." That's the core skill this module builds: counting how many times the innermost operation executes as a function of input size, then keeping only the dominant term.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `constant_lookup` | O(1) | O(1) |
| `linear_contains` | O(n) worst/average, O(1) best (target is first) | O(1) |
| `count_operations_for_nested_loop` | O(n^2) -- triangular sum n(n+1)/2 | O(1) |

Big O describes the worst case (or stated case) as input size grows without bound; it deliberately ignores constant factors and lower-order terms, which is why an O(n) algorithm with a huge constant can still be slower than an O(n^2) one on small, realistic inputs -- asymptotic notation is about *trend*, not a stopwatch reading. There's a second quiet assumption baked in: the **uniform cost model**, which treats every basic operation (one comparison, one memory access) as costing the same. Real hardware disagrees -- a read from CPU cache is roughly a hundred times faster than a read from main memory -- so an algorithm that scans memory sequentially can beat a "better" algorithm that jumps around, at sizes that matter. That gap between the paper model and the machine is exactly why this module pairs operation counting with actual measurement.

## Where You'll See This in the Real World

Every "will this scale?" conversation in software engineering is implicitly a Big O conversation: whether a database query degrades linearly or quadratically as row count grows, whether an API endpoint's response time is dominated by a nested loop over user records, whether a naive string-concatenation-in-a-loop turns an O(n) job into O(n^2). Interview-style algorithm questions exist largely because reasoning about growth rate is a proxy for whether someone can spot these problems before they hit production. Profilers and benchmarking tools (like Python's `timeit`) complement Big O by measuring wall-clock time on real hardware -- the two together answer "does this scale in theory?" and "is this actually fast enough here?"

## Tradeoffs & Alternatives

Counting operations on paper and timing code experimentally answer different questions and can disagree: a for-loop with a print statement inside might time slower than a vectorized equivalent doing the same O(n) work, because of interpreter overhead, cache locality, or I/O -- Big O says nothing about constant factors, and those constants are exactly what a stopwatch measures. Every other module in this curriculum leans on this vocabulary: binary search's O(log n) (see `02_binary_search`) is only a meaningful improvement over linear search's O(n) because you understand how those two curves diverge as n grows; a hash table's average O(1) lookup (see `11_hash_tables`) is worth learning to distrust in the worst case for exactly the reasons this module introduces.

## A Bit of History

The underlying notation was introduced by the German number theorist Paul Bachmann in 1894 to describe the growth of functions, and was popularized shortly after by Edmund Landau -- which is why Big O is sometimes called a "Landau symbol." It remained primarily a tool of pure mathematics for decades. Donald Knuth is widely credited with popularizing Big O notation specifically for algorithm analysis in computer science, notably through *The Art of Computer Programming* and a widely cited 1976 article standardizing its use, adapting a century-old mathematical tool into the standard vocabulary for describing algorithmic efficiency.
''',
    "01_memory_arrays_strings": '''
## What Problem Does This Solve?

Before you can reason about any data structure, you need a mental model of what a variable actually *is* in memory -- a name bound to a reference, not a box that contains a value directly. This module also tackles a concrete algorithmic problem: how do you get a collection of items into sorted order using only comparisons and swaps, with no fancy structure to lean on? `insertion_sort` solves that the way a person sorts a hand of playing cards: build up a sorted region one card at a time, sliding each new card left until it's in place. Naively, you might re-sort the whole list from scratch after adding each item -- insertion sort avoids that by keeping everything to the left of the current position already sorted, so it only has to find one correct spot per pass.

## Core Idea

The loop invariant in `insertion_sort` is: after the `i`-th outer iteration, `result[0:i+1]` is sorted. On each pass, `current = result[i]` is pulled out, and the inner `while` shifts every larger element in the sorted prefix one slot to the right (`result[j + 1] = result[j]`) until it finds `current`'s correct resting place. `shallow_alias_demo` illustrates the reference model directly: `alias = values` does not copy the list -- it binds a second name to the *same* list object, so `alias.append(...)` is visible through `values` too. That distinction between "a new name for the same object" and "a new object" is exactly why `insertion_sort` opens with `result = list(values)`: without that explicit copy, sorting would mutate the caller's original list as a side effect, the same aliasing behavior `shallow_alias_demo` is built to demonstrate. One caveat on that copy: `list(values)` is a **shallow** copy -- it creates a new list, but the elements inside are the *same objects* as before. For a flat list of numbers or strings that's all you need, but if the elements were themselves mutable (a list of lists, say), mutating an inner list through the copy would still be visible through the original; a fully independent clone requires `copy.deepcopy`, which recursively copies the elements too.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `insertion_sort` | O(n^2) worst/average, O(n) best (already sorted -- inner `while` never runs) | O(n) -- `list(values)` copies the input |
| `reverse_string` | O(n) | O(n) -- builds a new string |
| `shallow_alias_demo` | O(1) | O(1) -- no copy is made, that's the point |

The O(n) space for `insertion_sort` is worth flagging explicitly: many textbook descriptions call insertion sort "in-place," but *this* implementation makes a defensive copy up front (`result = list(values)`) rather than sorting the caller's list directly, trading a small memory cost for not mutating the input -- the same "don't silently mutate what was handed to you" lesson `shallow_alias_demo` teaches by contrast.

## Where You'll See This in the Real World

Insertion sort is rarely the sort of choice for large data, but it's genuinely used as the base case inside hybrid sorts -- CPython's own `sorted()`/Timsort uses a (binary) insertion sort to build up any natural run shorter than its minimum run length, a value it computes in the 32-64 element range, and many C library `qsort` implementations make the same switch for small sub-arrays, because insertion sort's low constant overhead beats recursive divide-and-conquer sorts (see `17_sorting_algorithms`) at small sizes. Insertion sort is also **stable** -- equal elements keep their original relative order, because the inner `while` only shifts *strictly greater* elements -- and that property is precisely why it's a safe building block inside a stable hybrid like Timsort (stability matters whenever you sort by one field of records that were already meaningfully ordered by another; see `17_sorting_algorithms`). The aliasing behavior in `shallow_alias_demo` is not a toy concern -- "why did modifying this list change something I didn't touch" is one of the most common real bugs in Python code, especially with mutable default arguments or objects passed into functions that mutate them unexpectedly.

## Tradeoffs & Alternatives

Insertion sort's O(n^2) worst case makes it a poor choice once n is large; merge sort and quick sort (`17_sorting_algorithms`) bring that down to O(n log n) by dividing the problem instead of shifting one element at a time, at the cost of more complex code and, for merge sort, extra O(n) auxiliary space on every level of recursion. Compared to keeping data in a linked list (`04_linked_lists`), an array's contiguous memory is what makes `result[j + 1] = result[j]` a cheap O(1) single-slot shift -- the same contiguity that makes binary search possible (`02_binary_search`) but makes *insertion at an arbitrary position* costly, since everything after it must move.

## A Bit of History

Insertion sort is one of the oldest sorting methods in computer science, closely modeling how people naturally sort physical objects by hand -- it has no single credited inventor or discovery date; it was already a known, obvious technique by the earliest days of programming and appears in essentially every algorithms textbook as a starting point. Donald Knuth's *The Art of Computer Programming, Volume 3* (1973) gives it a thorough formal treatment and traces related shifting-based sorting ideas back to manual data-processing methods that predate electronic computers entirely.
''',
    "03_recursion_and_invariants": '''
## What Problem Does This Solve?

Some problems are naturally defined in terms of smaller versions of themselves: `n!` is `n` times `(n-1)!`, the sum of a list is its first element plus the sum of the rest, and "is this list sorted" can be checked one adjacent pair at a time. Recursion solves these by letting a function call itself on a smaller piece of the same problem, trusting that the smaller call will return the right answer -- you only have to prove the logic works for one step plus a base case, not the whole problem at once. The naive alternative is writing a bespoke iterative solution for each such problem from scratch; recursion gives a uniform template (base case + recursive case) that applies broadly, though not always most efficiently.

## Core Idea

Every recursive function here follows the same shape: a **base case** that can be answered directly without recursing, and a **recursive case** that reduces the problem and trusts the recursive call to solve it. `factorial` bottoms out at `n in (0, 1)`; `recursive_sum` bottoms out when `start >= len(values)`, meaning there's nothing left to add. The trustworthy part of recursion is really an inductive argument -- literally proof by induction, wearing code: the base case is the induction's anchor, and the recursive case is the inductive step ("if `factorial(n-1)` is correct, then `n * factorial(n-1)` is correct for `factorial(n)`"). A loop invariant is the same idea aimed at iteration: it's the inductive hypothesis you re-establish on every pass of the loop, so base case : recursive case :: invariant-before-loop : invariant-preserved-each-iteration. `is_sorted`, by contrast, is written iteratively -- it walks the list with a single loop checking `values[i-1] > values[i]` at each step, so despite living in this module, it never calls itself. Its **loop invariant** is worth stating precisely: after each iteration of the loop, every adjacent pair examined so far has been non-decreasing; if that invariant ever fails, the function returns `False` immediately rather than continuing to check.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `factorial` | O(n) | O(n) call stack -- Python has no tail-call optimization |
| `recursive_sum` | O(n) | O(n) call stack, one frame per element |
| `is_sorted` | O(n) | O(1) -- plain iterative loop, no recursion |

The O(n) space for `factorial` and `recursive_sum` is not optional overhead -- every recursive call keeps its own stack frame alive until it returns, and Python does not collapse or optimize away tail calls the way some functional languages do (Scheme's language standard *requires* tail-call elimination, so an idiomatic Scheme loop is literally a recursive call that reuses its own frame -- Python deliberately chose not to do this, partly to keep stack traces intact). That means `recursive_sum` on a list of a few thousand items can hit Python's default recursion limit (1000 frames) and raise `RecursionError` well before it hits any asymptotic wall, exactly the same practical caveat the graphs module flags for recursive `dfs` (see `16_graphs`).

## Where You'll See This in the Real World

Tree and graph traversal (see `06_binary_search_trees`, `16_graphs`) are naturally recursive because trees are themselves recursively defined -- a tree is a node plus two smaller trees. Parsers and compilers use recursive descent to handle nested grammar (an expression can contain a parenthesized expression, which can contain another expression). Divide-and-conquer sorts like merge sort (`17_sorting_algorithms`) are recursion applied to the "split, solve smaller pieces, combine" pattern. Loop invariants, the non-recursive half of this module, are the backbone of formally proving any loop-based algorithm correct -- including the shrinking-search-space invariant behind binary search (`02_binary_search`).

## Tradeoffs & Alternatives

Every recursive function can be rewritten iteratively with an explicit stack, trading Python's automatic call-stack bookkeeping for a manual one you control -- `depth_first_order` in `05_stacks_and_queues` is exactly that rewrite of recursive DFS, using an explicit `Stack` instead of the call stack, which avoids Python's recursion-depth ceiling entirely. Recursion tends to produce shorter, more directly-provable code when the problem is naturally self-similar (trees, nested structures), while iteration is usually the safer default in Python specifically because of the recursion limit and the per-frame memory cost that a tight iterative loop doesn't pay.

## A Bit of History

The mathematical theory underlying recursion -- recursive function theory -- was developed in the 1930s by logicians including Kurt Godel, Alonzo Church, and Stephen Kleene as part of formalizing what it means for a function to be "computable," well before electronic computers existed to run such functions. The formal tool for proving loops correct, the loop invariant, is most associated with Robert W. Floyd's 1967 paper "Assigning Meanings to Programs" and was extended into a full axiomatic system for reasoning about programs by C.A.R. Hoare in 1969 -- together their work is the foundation of what's now called Hoare logic, still the standard framework for formally verifying loop-based code.
''',
    "04_linked_lists": '''
## What Problem Does This Solve?

An array needs one contiguous block of memory, so inserting or removing an element from the middle means shifting every element after it -- expensive, and it also means growing the array can require allocating an entirely new, larger block and copying everything over. A linked list solves the insertion/removal problem by giving up contiguity: each element (`Node`) stores its value plus a reference to the *next* node, so the collection can grow one node at a time, scattered anywhere in memory, and inserting a node just means rewiring a couple of references instead of shifting anything. The cost of that flexibility is that you lose the array's ability to jump straight to index `k` -- you can only get there by walking references one at a time from the front.

## Core Idea

`LinkedList` tracks a single `head` reference; everything else is reached by following `.next` pointers, one node at a time -- this is a **singly** linked list, and critically, it keeps no `tail` reference. `prepend` exploits that structure directly: `self.head = Node(value, self.head)` creates a new node whose `.next` is the old head, then repoints `head` to it -- a pure O(1) operation touching only two references, no matter how long the list is. `append`, `delete`, and `to_list` all have to *find* their target first by walking `current = current.next` from `self.head`, because there's no shortcut to "the end" or to any middle node without traversing from the front. `delete` demonstrates the classic linked-list rewiring pattern: track both `previous` and `current` as you walk, and when you find the target, splice it out by pointing `previous.next` past it (`previous.next = current.next`) -- or, if the match is the very first node, repoint `self.head` itself, since there's no `previous` to update. That head-special-case is common enough that there's a standard trick to erase it: a **sentinel** (or dummy) node -- a permanent, valueless node sitting before the real head -- means every real node has a `previous`, so the "is it the first node?" branch disappears and one splice rule covers everything. This implementation keeps the special case visible on purpose, because handling it by hand is the lesson.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `prepend` | O(1) | O(1) |
| `append` | O(n) -- no tail pointer, must walk to the end | O(1) |
| `delete` | O(n) worst case -- must walk to find the target | O(1) |
| `to_list` | O(n) | O(n) for the returned list |

The O(n) `append` is a direct, load-bearing consequence of this specific implementation choosing not to maintain a `tail` reference -- a design that keeps `Node`/`LinkedList` simpler to reason about but means repeatedly appending to build up a list of length n costs O(n^2) total, not O(n). A doubly linked list or one that tracks `tail` explicitly would make `append` O(1), at the cost of extra bookkeeping on every insert and delete to keep that second reference correct.

## Where You'll See This in the Real World

`collections.deque` in Python's standard library is implemented as a doubly linked list of blocks internally, which is exactly why it offers O(1) append/pop from *both* ends, unlike a plain Python list (see how `05_stacks_and_queues` relies on `deque` for its `Queue`). Operating system kernels use linked lists pervasively for things like process scheduling queues and free-memory block lists, precisely because insertion and removal must be O(1) without shifting other entries. Undo/redo history and music-player "next track" chains are natural fits for the prepend/traverse pattern this module builds.

## Tradeoffs & Alternatives

An array-backed list gives O(1) random access by index and better cache locality (contiguous memory means fewer cache misses while scanning), but insertion/deletion in the middle costs O(n) due to shifting -- exactly the tradeoff `01_memory_arrays_strings`'s `insertion_sort` pays for repeatedly with `result[j + 1] = result[j]`. The linked list also pays a real memory tax the big-O table hides: every element carries a whole extra `Node` object (in CPython, dozens of bytes of object header plus the `next` reference) just to hold one value, where an array of n values stores them with essentially no per-element overhead beyond the references themselves. A third variant, the **circular** linked list -- the last node's `next` points back to the first instead of `None` -- suits inherently cyclic workloads like round-robin scheduling, where "after the last, wrap to the first" is the natural traversal. A linked list flips that: O(1) insertion/deletion at a known position (once you're there), but O(n) just to *reach* that position, and no way to binary search it at all (see `02_binary_search`, which explicitly requires random access). Stacks and queues (`05_stacks_and_queues`) are often taught as abstract LIFO/FIFO APIs that could be backed by either a linked list or an array -- this module's `LinkedList` shows the pointer-rewiring machinery that a linked-list-backed version of those structures would need internally.

## A Bit of History

The linked list is among the oldest data structures in computer science, developed by Allen Newell, Cliff Shaw, and Herbert A. Simon in the mid-1950s for their Information Processing Language (IPL), built to support the list-manipulation needs of early AI programs like the Logic Theorist. That work directly influenced John McCarthy's design of Lisp shortly after, a language built almost entirely around linked-list (cons-cell) structures -- making the linked list one of the few data structures whose early history is unusually well documented and attributed.
''',
    "05_stacks_and_queues": '''
## What Problem Does This Solve?

Plenty of algorithms need to track "what to do next" in a specific order, and the order itself is the whole algorithm -- explore the most recently discovered option first, or explore things in the order you discovered them. A generic list technically supports both (`.append`/`.pop()` from the end, or `.append`/pop from the front), but exposing the *general* list API invites bugs like popping from the wrong end by accident. `Stack` and `Queue` solve this by offering a narrow, purpose-built interface -- push/pop for last-in-first-out, enqueue/dequeue for first-in-first-out -- and, more importantly, this module uses that narrow interface as the engine for two different graph traversal orders: `depth_first_order` and `breadth_first_order` are identical except for which of these two structures drives the frontier.

## Core Idea

`Stack` wraps a plain Python `list`, pushing and popping from the end (`self._items.append`, `self._items.pop()`) -- that end is cheap because Python lists are backed by a resizable array with spare capacity, so no shifting is needed. `Queue` wraps `collections.deque` rather than a list, and that choice is deliberate: `enqueue` appends to the right, `dequeue` pops from the left (`popleft()`), and `deque` is specifically implemented (as a doubly linked block structure, see `04_linked_lists`) to make *both* ends O(1) -- a plain list's `pop(0)` would have to shift every remaining element down by one. `breadth_first_order` and `depth_first_order` reuse the exact same traversal skeleton -- track a `seen` set, pull one node from the frontier, record it, push its unvisited neighbors -- and differ only in whether that frontier is a FIFO `deque` (explore in discovery order, level by level) or a LIFO `Stack` (explore the most recently discovered branch first, diving deep before backtracking). One subtle line in `depth_first_order` deserves a comment it doesn't have: neighbors are pushed in `reversed(...)` order. A stack pops last-in-first-out, so pushing `[b, c]` as-is would visit `c` before `b`; reversing before pushing makes the traversal visit each node's neighbors in their listed order, matching what recursive DFS would do.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `Stack.push` / `Stack.pop` | Amortized O(1) (list append/pop from the end) | O(1) per call |
| `Queue.enqueue` / `Queue.dequeue` | O(1) (deque append/popleft at either end) | O(1) per call |
| `breadth_first_order` / `depth_first_order` | O(V + E) | O(V) for the seen set and frontier |

"Amortized" for the stack matters: an individual `list.append` occasionally triggers an internal resize and copy, but Python overallocates so that cost is spread thin across many calls, averaging out to O(1) -- the same amortized-doubling idea the hash table's resize relies on (see `11_hash_tables`). The queue's O(1) on *both* ends is the entire reason it's built on `deque` instead of a list -- swap in a list and `dequeue`'s `pop(0)` becomes O(n), silently turning `breadth_first_order` from O(V+E) into O(V^2) on a dense frontier.

## Where You'll See This in the Real World

Function call stacks (the mechanism behind every recursive call in `03_recursion_and_invariants`), undo/redo history, and expression evaluation (matching parentheses, evaluating postfix notation) are classic stack use cases. Task schedulers, print queues, and message brokers are FIFO queues by design -- first request in, first one served. `breadth_first_order`'s traversal pattern is exactly how BFS finds shortest paths in unweighted graphs and how web crawlers explore links level by level (see `16_graphs` for the full BFS/DFS treatment with weighted variants like Dijkstra).

## Tradeoffs & Alternatives

Both structures here trade the flexibility of a general-purpose list for a restricted, hard-to-misuse API -- you cannot accidentally pop from the wrong end because the interface doesn't expose the other end at all. Backing `Stack` with an array-based Python list (as done here) versus a linked list (`04_linked_lists`) is largely a wash in big-O terms for push/pop at one end, but the array version has better cache locality; a linked-list-backed stack would need a `head` reference only, no traversal, since every operation happens at one fixed end. For priority-based ordering rather than strict insertion order, a heap-backed priority queue (`08_heaps_priority_queues`) is the right structure -- these FIFO/LIFO structures don't reorder by priority.

## A Bit of History

The stack as a formal data structure is generally credited to Friedrich L. Bauer and Klaus Samelson, who filed a patent on the technique (describing it via the "cellar principle") in the late 1950s for use in compiler expression evaluation; related mechanisms for deferred computation had been informally sketched even earlier, including by Alan Turing, so the precise "first" is somewhat contested and best treated as a mid-to-late-1950s development rather than a single dated invention. The queue as an abstract concept is far older, rooted directly in everyday first-come-first-served waiting lines, and its formal treatment in computer science (particularly through queueing theory) draws on Agner Krarup Erlang's early-20th-century work analyzing telephone traffic.
''',
    "06_binary_search_trees": '''
## What Problem Does This Solve?

A sorted array supports O(log n) search (`02_binary_search`), but inserting into it is O(n) because everything after the insertion point has to shift. A linked list (`04_linked_lists`) supports O(1) insertion at a known point, but has no way to binary search at all -- there's no random access to jump to a midpoint. A binary search tree solves both at once by arranging nodes so the *tree shape itself* encodes sorted order: at every node, everything in the left subtree is smaller and everything in the right subtree is larger. That single ordering rule lets you search, insert, and traverse in sorted order all in roughly O(log n) -- when the tree stays balanced.

## Core Idea

The invariant is recursive and simple: for any `BSTNode`, every key in `left` is less than `root.key`, and every key in `right` is greater. `insert` walks that invariant to find where a new key belongs -- if `key < root.key` it recurses left, if `key > root.key` it recurses right, and rebuilds the path back up by reassigning `root.left`/`root.right` to the recursive call's return value. Note that if `key == root.key`, neither branch fires and the function just returns `root` unchanged -- this implementation silently drops duplicate keys rather than storing them or raising an error. `contains` exploits the exact same invariant but iteratively, using a `while` loop and a single `current` pointer instead of recursion, because search doesn't need to remember a path back up the way insertion's rebuild does. `inorder` visits left subtree, then the node itself, then right subtree, and because of the BST invariant that traversal order *is* sorted order -- a direct, elegant consequence of how the tree was built, not a separate sorting step. One core operation is deliberately absent from this module: **deletion**. It's the genuinely tricky one, with three cases of increasing difficulty -- a leaf just detaches; a node with one child is replaced by that child; but a node with *two* children can't simply be removed without orphaning a subtree, so the standard move is to overwrite its key with its in-order successor (the smallest key in its right subtree, which by the invariant is the next key in sorted order) and then delete that successor instead -- a node guaranteed to have at most one child, reducing the hard case to an easy one.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `insert` | O(h) where h is tree height -- O(log n) average, O(n) worst case | O(h) call stack (recursive) |
| `contains` | O(h) -- O(log n) average, O(n) worst case | O(1) (iterative, no recursion) |
| `inorder` | O(n) -- visits every node once | O(h) call stack, plus O(n) for the returned list |

The O(n) worst case is the module's central "balance risk": this implementation does no rebalancing, so inserting already-sorted keys (1, 2, 3, 4, 5...) degenerates the tree into a straight chain where every node has only a right child -- at that point `insert` and `contains` are no better than the linked list's O(n) traversal (`04_linked_lists`), despite looking like a tree in the code. Average-case O(log n) height assumes reasonably random insertion order, not a guarantee.

## Where You'll See This in the Real World

Balanced BST variants back many standard-library ordered containers -- Java's `TreeMap`/`TreeSet` and C++'s `std::map`/`std::set` are typically red-black trees, a self-balancing BST. Filesystem directory structures and database range-query indexes conceptually rely on the same "left is smaller, right is bigger" invariant, though production databases usually widen it into a B-tree for disk efficiency (see `13_b_trees`). Expression parsing and priority-ordered scheduling can also lean on ordered-tree structures for maintaining sorted state under frequent insertion.

## Tradeoffs & Alternatives

This module's BST has no self-balancing, so its worst-case height is unbounded; production systems use self-balancing variants (AVL trees, red-black trees) that perform extra rotation work on insert/delete specifically to guarantee O(log n) height no matter the insertion order -- a direct fix for the exact failure mode described above. B-trees (`13_b_trees`) solve a related but distinct problem: instead of bounding height with rotations, they widen each node to hold many keys, which matters when each level of descent is an expensive disk read rather than an in-memory comparison. Compared to a hash table (`11_hash_tables`), a BST keeps keys in sorted order and supports range queries and in-order traversal, which a hash table cannot do efficiently -- the same ordered-vs-hashed tradeoff discussed there.

## A Bit of History

Binary search trees as a general technique emerged from multiple independent lines of work around 1960 rather than a single credited inventor, making it one of the harder data structures in this curriculum to attribute precisely -- treat "who first described the BST" as an open, softly-answered question rather than a settled fact. What is precisely dated is the fix for the unbalanced-tree problem this module's implementation exhibits: Georgy Adelson-Velsky and Evgenii Landis published the AVL tree in 1962, the first self-balancing binary search tree, guaranteeing O(log n) height by performing local rotations after insertions and deletions that would otherwise unbalance the tree.
''',
    "07_tries": '''
## What Problem Does This Solve?

Autocomplete needs to answer "which words start with `da`?" fast, over a dictionary that might hold hundreds of thousands of entries. Storing words in a hash table (`11_hash_tables`) gives you O(1) exact lookup, but hashing destroys any relationship between similar strings -- `"data"` and `"date"` hash to unrelated buckets, so "give me everything starting with this prefix" forces a full scan. A trie solves this by indexing strings character by character instead of hashing them whole: every prefix in the dataset becomes a shared path from the root, so words with a common prefix literally share the same nodes.

## Core Idea

Each `TrieNode` holds a `children` dict (mapping the next character to the next node) and an `is_word` flag marking "a complete word ends here, not just a prefix." `add` walks the word one character at a time, using `children.setdefault(char, TrieNode())` to reuse an existing branch or create a new one, then marks the final node's `is_word = True`. `contains` does the same walk but fails fast the moment a character isn't present, and requires `is_word` at the end -- this is what distinguishes it from `starts_with`, which walks the same path but doesn't care whether that final node terminates a real word. `autocomplete` combines both ideas: first it walks down to the node representing the prefix (returning `[]` immediately if the prefix isn't even present), then runs a DFS from that node, collecting every word beneath it, visiting children in sorted order so results come back alphabetically.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `add` | O(k), k = length of the word | O(k) new nodes in the worst case (no shared prefix) |
| `contains` / `starts_with` | O(k) | O(1) extra |
| `autocomplete` | O(p + s log b + t) -- p = prefix length, s = nodes in the matching subtree, b = branching factor per node (from `sorted(children.items())`), t = total characters across all matched words (from `path + char` string building) | O(t) for the result list |

Unlike a hash table or BST, trie operations don't depend on how many *other* words are stored -- only on the length of the word or prefix you're asking about. That's the whole appeal for prefix queries. `autocomplete`'s cost is dominated by how many words actually match, not the size of the whole dictionary, but note this implementation rebuilds the growing string via `path + char` at every recursive call, which is O(k) per concatenation rather than O(1) -- fine for typical word lengths, but a real cost if this were applied to much longer strings.

## Where You'll See This in the Real World

Autocomplete and search-as-you-type in browsers, IDEs, and phone keyboards are the canonical trie use case. IP routing tables use a binary trie variant to find the longest matching prefix for a destination address (longest-prefix match). Spell-checkers use tries to enumerate "words within one edit of this prefix." Some compilers and interpreters use trie-like structures for tokenizing keyword sets efficiently.

## Tradeoffs & Alternatives

A hash table (`11_hash_tables`) beats a trie for pure exact-match membership -- O(1) average versus O(k) -- and uses less memory when words don't share prefixes, since a trie's per-character node overhead (a whole `TrieNode` with its own `children` dict per character) can exceed the string itself for sparse dictionaries. The standard fix for that memory cost is the **compressed trie** (radix tree, or Patricia trie): collapse every chain of single-child nodes into one edge labeled with the whole substring, so `"data"` alone costs one node instead of four, and nodes only appear where paths actually branch -- the structure production systems (IP routing tables, Linux's kernel radix trees) actually use. A trie wins decisively the moment you need prefix queries, which a hash table cannot answer without scanning every key. A binary search tree (`06_binary_search_trees`) of sorted words can also answer prefix queries (via range search), but each comparison there costs O(k) to compare two whole strings, and you pay O(log n) of those -- a trie does one character-comparison per level and only as many levels as the string is long, independent of how many other words exist.

## A Bit of History

The name "trie" comes from "re**trie**val," coined by Edward Fredkin in a 1960 paper describing the structure for information retrieval, though pronounced "try" by most practitioners to distinguish it from "tree" in speech. Similar prefix-tree structures were independently described by Rene de la Briandais around the same period. Beyond that, precise credit for "who first used a trie" is not as cleanly settled as, say, the B-tree's origin, so it's fairest to treat Fredkin's naming as the well-documented anchor point rather than a claim of sole invention.
''',
    "08_heaps_priority_queues": '''
## What Problem Does This Solve?

A task scheduler, an event simulator, and Dijkstra's algorithm all share the same need: repeatedly pull out the "most urgent" item from a changing collection. A sorted list keeps the minimum at index 0 (O(1) to peek), but inserting a new item means finding its place and shifting everything after it -- O(n). An unsorted list makes insertion O(1) but finding the minimum means scanning everything -- also O(n). A binary heap solves this by only *partially* ordering the data: not fully sorted, but structured enough that the minimum (or maximum) is always accessible in O(1) and both insertion and removal cost only O(log n).

## Core Idea

`MinPriorityQueue` stores `(priority, item)` pairs in a plain Python list, `self._heap`, using the standard implicit binary tree encoding: the children of index `idx` live at `2*idx + 1` and `2*idx + 2`. The invariant is the **heap property**: every node's priority is less than or equal to both of its children's priorities -- so the smallest element is always at index 0, but siblings and deeper nodes are not required to be sorted relative to each other, which is the whole reason a heap is cheaper to maintain than a fully sorted structure. (This is a **min-heap**; flipping the comparison gives a **max-heap** where the *largest* element sits at the root. Python's `heapq` only provides min-heaps, so the idiomatic way to get max-heap behavior is to push negated priorities and negate again on the way out -- the smallest negative is the largest original.) `push` appends the new pair at the end (preserving the tree's shape) then calls `_sift_up` to swap it toward the root until the heap property is restored. `pop` swaps the last element into the root's position (again preserving shape), removes what was the actual root, then calls `_sift_down` to swap that misplaced element toward its correct depth. `update_priority` is notably different from the other two: it does a linear scan through `self._heap` to find the target item by value, then sifts in the appropriate direction depending on whether the new priority is smaller or larger than the old one.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `push` | O(log n) -- append is O(1), `_sift_up` bubbles at most tree-height levels | O(1) extra |
| `pop` | O(log n) -- `_sift_down` bubbles at most tree-height levels | O(1) extra |
| `update_priority` | O(n) -- linear scan to find the item, then O(log n) to resift | O(1) extra |
| `heapsort` | O(n log n) -- n pushes, each O(log n), then n pops, each O(log n) | O(n) for the heap |
| `is_min_heap` | O(n) -- checks every parent/child pair once | O(1) extra |

The O(n) cost of `update_priority` is worth calling out explicitly: this is a **decrease-key** operation, and finding the item to update is the bottleneck, not the resift. Python's own `heapq` module doesn't support decrease-key at all for exactly this reason -- it's why `16_graphs`'s Dijkstra implementation sidesteps the problem entirely with lazy deletion (pushing a fresh, smaller entry and skipping stale ones on pop) rather than searching for and updating an existing entry in place.

## Where You'll See This in the Real World

Python's `heapq` module and Java's `PriorityQueue` are binary heaps used directly for task scheduling, event-driven simulation, and merging sorted streams. Operating system schedulers use priority queues to decide which process runs next. Dijkstra's shortest-path algorithm and Prim's minimum spanning tree algorithm (both in `16_graphs`) are built directly on top of a min-heap to always expand the cheapest known frontier node next. Huffman coding, used in compression formats like DEFLATE (zip, gzip, PNG), repeatedly merges the two lowest-frequency nodes using a min-heap.

## Tradeoffs & Alternatives

Compared to a sorted array, a heap gives up full ordering (you cannot cheaply ask "what's the 5th smallest?") in exchange for O(log n) insert instead of O(n). Compared to a binary search tree (`06_binary_search_trees`), a heap is simpler and uses less memory (no left/right pointers -- just a flat array), but a BST supports fast arbitrary search and in-order traversal, which a heap does not (finding an arbitrary item in a heap, as `update_priority` shows, is O(n)). If you need both "find by key" and "find the minimum" efficiently, a hash table (`11_hash_tables`) tracking positions alongside the heap array -- an "indexed heap" -- fixes `update_priority`'s O(n) cost, at the price of extra bookkeeping this implementation deliberately leaves out for simplicity.

## A Bit of History

The binary heap and heapsort were introduced by J. W. J. Williams in a 1964 paper. Robert W. Floyd published an improved, in-place, linear-time heap-construction method shortly after, which is the "build-heap" trick most textbooks present today -- but it's worth noting that this module's `heapsort` builds its heap by pushing elements one at a time (n calls to `push`, each O(log n)), which is the straightforward O(n log n) construction, not Floyd's O(n) build-heap optimization.
''',
    "09_grids_spatial_search": '''
## What Problem Does This Solve?

"Find the nearest coffee shop to my location" is a spatial query: given a query point, find the closest point among many, using 2D (or higher-dimensional) distance rather than equality. `nearest_linear` answers this the obvious way -- compute the distance to every point and keep the minimum -- which is correct but means every single query touches every single point, no matter how far away. A grid-based spatial index solves this by bucketing points into fixed-size cells, so a query can restrict its attention to nearby cells instead of the entire dataset, most of the time.

## Core Idea

`grid_cell` maps a continuous `(x, y)` point to a discrete `(col, row)` bucket by dividing each coordinate by `cell_size` and flooring it. `build_grid` groups every point into a dict keyed by its cell. `nearest_grid` then tries to exploit this structure: it first checks the query point's own cell for close matches, then -- and this is the part worth reading carefully -- it loops over **every occupied cell in the grid** (`for cell, pts in grid.items()`), computing the minimum possible distance from the query point to that cell's bounding box (via clamping the query coordinates into the cell's `[min, max]` range) before deciding whether to bother checking the actual points inside. This bounding-box check is a genuine pruning optimization -- it lets `nearest_grid` skip scanning the *points* inside distant cells -- but it does not skip the *cells* themselves; the outer loop still visits every occupied cell unconditionally.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `grid_cell` | O(1) | O(1) |
| `build_grid` | O(n) | O(n) |
| `nearest_linear` | O(n) always | O(1) extra |
| `nearest_grid` | O(c) to visit all occupied cells, plus O(p) for points in cells that pass the bounding-box prune, where c = number of occupied cells and p <= n | O(1) extra beyond the grid |

This is the detail worth being honest about: `nearest_grid` is **not** O(1) or even sublinear in the worst case. Because it iterates every occupied cell to compute a bounding-box distance, its best case is still O(c) -- proportional to how many cells are occupied, not how many are actually near the query -- and its true worst case degrades to O(n) if `cell_size` is chosen so poorly that most points end up close enough to survive the prune (e.g., cells much larger than the average nearest-neighbor distance, or a very unevenly clustered dataset). The performance of this structure is entirely dependent on tuning `cell_size` to roughly match the density of the data -- too small and points smear across a huge number of nearly-empty cells (the O(c) cell walk dominates); too large and every point crowds into a few cells the prune can't eliminate (back to a linear point scan). Get it wrong in either direction and this is just a slower way to do a linear scan. The production version of this idea fixes the all-cells walk too: instead of iterating every occupied cell, start at the query point's own cell and search outward in expanding **rings** of neighboring cells, stopping as soon as the best distance found so far is smaller than the distance to the next ring -- making query cost proportional to how far away the answer actually is, not to how many cells the dataset occupies. This implementation keeps the simpler all-cells loop so the bounding-box pruning idea stays front and center.

## Where You'll See This in the Real World

Uniform spatial grids (also called "bucket grids" or "bin-lattice" structures) are a staple of real-time collision detection in physics engines and games, where objects are rebinned into grid cells every frame and only same-cell/neighbor-cell pairs are checked for collisions. Geographic information systems use grid indexing to accelerate "find nearby points of interest" queries. Particle simulations use spatial hashing grids to find nearby particles for force calculations without checking every pair.

## Tradeoffs & Alternatives

`10_spatial_trees` solves the exact same nearest-neighbor problem with a k-d tree instead of a grid, and the contrast is instructive: a grid requires you to choose `cell_size` up front, and picking it badly (too large, too small, or mismatched to non-uniform point density) can make performance collapse toward linear scan, as shown above. A k-d tree adapts to the data's actual distribution automatically -- it partitions on the median at each level, so dense and sparse regions are both handled reasonably without any tuning parameter -- at the cost of a more complex, tree-structured implementation and O(n log n)-ish build time versus a grid's O(n) build. Neither structure has a smaller worst case than the other in adversarial conditions, but the grid's worst case is more directly your own fault (bad tuning), while the tree's worst case is more inherent to the data's structure.

## A Bit of History

Uniform grid spatial indexing doesn't have a single well-documented inventor or founding paper the way binary search or the B-tree do -- it emerged gradually from computational geometry and computer graphics research through the 1970s-80s as a practical, easy-to-implement alternative to tree-based spatial indexes, and remains one of the first techniques taught for spatial partitioning specifically because the underlying idea (divide space into equal boxes) is so directly intuitive.
''',
    "10_spatial_trees": '''
## What Problem Does This Solve?

Nearest-neighbor search on 2D (or higher-dimensional) points needs an ordering the way binary search needs sorted data -- but points don't have one natural total order the way numbers do. `09_grids_spatial_search` solves this with a fixed-size grid, which works well but needs `cell_size` tuned to the data. A k-d tree ("k-dimensional tree") solves the same problem without any tuning parameter, by recursively splitting the point set in half using the *data itself* -- alternating which coordinate axis it splits on at each level -- so the tree's shape naturally adapts to however the points happen to be distributed.

## Core Idea

`kd_tree` builds the structure recursively: at each call, it picks a splitting `axis` (alternating x, y, x, y... as `depth % len(points[0])`), sorts the current point set along that axis, and picks the *median* point as this node's value -- everything before the median goes left, everything after goes right. Because the split axis rotates with depth, the tree carves space with alternating vertical and horizontal cuts, each one balanced around the median point. `nearest_in_tree` searches by first descending toward the query point the same way binary search descends toward a target -- following whichever child is on the same side of the splitting axis as the query -- to quickly find a good candidate `best`. Then, critically, it checks the other branch too: `abs(query[axis] - point[axis]) < dist(best, query)` asks "could a point on the *other* side of this split still be closer than my current best?" If the query point is close enough to the splitting line, the true nearest neighbor could be on the other side, so the search backtracks into that branch; if not, that whole subtree is safely pruned.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `kd_tree` (build) | O(n log^2 n) -- O(log n) levels of recursion, each re-sorting its subset in O(m log m), summing to O(n log^2 n) rather than the O(n log n) a textbook median-of-medians build would achieve | O(n) for the tree |
| `nearest_in_tree` | O(log n) average for well-balanced, low-dimensional data; O(n) worst case | O(log n) average recursion depth |

The build cost here is a direct consequence of this specific implementation: it calls `sorted()` on the full point list at *every* recursive call rather than partitioning around a precomputed median in linear time, so the sort cost compounds across O(log n) levels. `nearest_in_tree`'s worst case matters too -- if the pruning check almost always concludes "yes, check the other side," the search degenerates toward visiting most of the tree, which is exactly what happens as the number of dimensions grows (the well-known "curse of dimensionality" for k-d trees) or when points are adversarially clustered near splitting boundaries.

## Where You'll See This in the Real World

k-d trees are used in computer graphics and computational geometry for nearest-neighbor and range queries -- ray tracing acceleration structures, photon mapping, and mesh processing. Machine learning libraries like scikit-learn use k-d trees (and the related ball tree) to accelerate k-nearest-neighbors classification and radius queries when the number of dimensions is modest. Robotics and motion-planning systems use k-d trees to efficiently find the nearest previously-explored configuration in algorithms like RRT (Rapidly-exploring Random Trees).

## Tradeoffs & Alternatives

`09_grids_spatial_search` and this module solve the identical nearest-neighbor problem with fundamentally different strategies: the grid partitions *space* into fixed-size boxes regardless of where the data actually is, while the k-d tree partitions the *data* itself into balanced halves, adapting automatically to dense and sparse regions alike. The grid is simpler to build (O(n), no sorting) but its performance hinges on choosing `cell_size` well; the k-d tree needs no tuning but costs more to build and, in high dimensions, its pruning check tends to fail to eliminate branches, degrading toward a full scan -- the same curse of dimensionality that affects most tree-based spatial indexes (a rough rule of thumb: past a couple dozen dimensions, k-d trees stop beating brute force, which is why high-dimensional workloads like embedding search reach for ball trees or approximate methods like locality-sensitive hashing instead). Nearest-neighbor isn't the only query the splitting structure supports, either: the same axis-aligned cuts answer **range queries** ("all points inside this rectangle") by descending only into subtrees whose region overlaps the query box. A quadtree (not implemented in this module, but a common relative) takes a third approach, recursively subdividing 2D space into four fixed quadrants rather than splitting on the data's median, which is closer in spirit to the grid's fixed-partition approach but hierarchical.

## A Bit of History

The k-d tree was introduced by Jon Louis Bentley in a 1975 paper, "Multidimensional Binary Search Trees Used for Associative Searching" -- the same Bentley whose *Programming Pearls* later became a classic reference for binary search itself (see `02_binary_search`). The quadtree, a related but distinct spatial-partitioning idea, is credited to Raphael Finkel and Jon Louis Bentley in a 1974 paper -- the same Bentley again -- making the two structures near-contemporaries developed by overlapping researchers.
''',
    "12_caches": '''
## What Problem Does This Solve?

Fetching data -- from disk, from a database, from a network call -- is slow. Recomputing an expensive function twice is wasteful. A cache solves this by remembering recent results, so a repeated request can be answered instantly instead of redone from scratch. But memory isn't infinite, so a cache needs an eviction policy: when it's full and something new needs to go in, what gets thrown out? **Least Recently Used (LRU)** is one answer: throw out whatever hasn't been touched in the longest time, on the theory that data accessed recently is likely to be accessed again soon (temporal locality).

## Core Idea

`LRUCache` is built directly on `collections.OrderedDict`, which is itself a hash table (`11_hash_tables`) plus a doubly linked list tracking insertion/access order -- this module doesn't reimplement either piece, it composes them. That combination is exactly what makes LRU efficient: the hash table gives O(1) lookup by key, and the linked list gives O(1) reordering to track recency, without either structure alone being sufficient (a plain hash table has no concept of order; a plain linked list has no O(1) lookup by key). The recency invariant is maintained by two operations: `move_to_end(key)`, called on every `get` and every `put` of an existing key, which slides that key to the "most recently used" end of the ordering; and `popitem(last=False)`, called in `put` only when the cache exceeds `capacity`, which evicts from the *opposite* end -- the least recently used entry. `get` returning `None` for a missing key (rather than raising) mirrors the common "soft miss" contract caches expose to callers.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `get` | O(1) average -- one hash lookup plus one `move_to_end` | O(1) extra |
| `put` | O(1) average -- one hash insert/update, one `move_to_end`, and at most one `popitem` | O(1) extra |
| `keys_oldest_to_newest` | O(n) -- reads out the full ordering | O(n) for the returned list |
| Overall cache | -- | O(capacity) total, bounded by construction |

Every operation's O(1) average cost is inherited directly from `OrderedDict`'s hash table backing -- same average/worst-case caveat as any hash table (`11_hash_tables`): a pathological hash function or adversarial key distribution could in theory degrade this, though Python's dict implementation makes that a non-issue in practice for normal keys.

## Where You'll See This in the Real World

LRU (and its many variants) is one of the most widely deployed caching policies in computing: CPU cache lines, operating system page-replacement algorithms, database buffer pools (e.g., MySQL InnoDB's buffer pool), CDN edge caches, and application-level caches like `functools.lru_cache` in Python's own standard library, which uses this exact strategy to memoize function results.

## Tradeoffs & Alternatives

The direct comparison worth making explicit: `LRUCache` here is essentially `11_hash_tables`'s hash table with a recency-tracking layer bolted on -- the same O(1) average lookup, plus O(1) eviction bookkeeping that a bare hash table has no way to express (a bare hash table has no notion of "oldest" without an auxiliary structure). LRU itself is a heuristic, not optimal -- it can be fooled by scanning access patterns (a one-time sweep through a large dataset evicts everything actually reused soon after), which is why alternatives like LFU (Least Frequently Used, tracking access counts) or ARC (Adaptive Replacement Cache, blending recency and frequency) exist for workloads where LRU's "recency implies future use" assumption breaks down. Capacity is also only one of two reasons real caches drop entries: the other is **freshness**. Production caches usually attach a TTL (time-to-live) to each entry so stale data expires even when there's plenty of room, because the harder problem than "what do I evict?" is "is what I cached still *true*?" -- cache invalidation, famously one of the "two hard things in computer science." Caches that sit in front of writable data face a further policy choice: **write-through** (update the cache and the backing store together -- simple, always consistent, every write pays full price) versus **write-back** (update only the cache and flush later -- fast writes, but now the cache holds the only copy of recent changes, and a crash can lose them). Compared to a Bloom filter (`14_bloom_filters`), which answers "have I possibly seen this before?" with no eviction or value storage at all, a cache like this one actually stores and returns values, at the cost of the bounded memory this eviction policy exists to manage.

## A Bit of History

LRU-style page replacement dates to operating-system virtual memory research in the 1960s, driven by the practical need to decide which memory pages to evict when physical RAM filled up; unlike the B-tree or Bloom filter, LRU doesn't trace to one clean, well-documented founding paper or inventor, so it's fairer to describe it as a policy that emerged from and was refined by mainstream OS research through the 1960s-70s rather than crediting a specific date or person.
''',
    "14_bloom_filters": '''
## What Problem Does This Solve?

Checking "have I seen this before?" against a huge set -- billions of URLs, a password blocklist, every element ever inserted into a distributed cache -- can cost a lot of memory if you store every item exactly, in a hash table (`11_hash_tables`) or otherwise. A Bloom filter solves this by giving up exactness: it answers "definitely not present" or "maybe present," using a fixed, tiny bit array no matter how many items you add, at the cost of occasional false positives (it might say "maybe" for something never actually added) but with the guarantee of **zero false negatives** (if it says "definitely not," that's always correct).

## Core Idea

`BloomFilter` holds a `bits` array of `size` booleans, all initially `False`. `_indexes` is the mechanism that makes this work: for a given item, it generates `hash_count` different bit positions by hashing the item combined with `hash_count` different seeds (`hash((seed, text)) % self.size`) -- this simulates having several independent hash functions using Python's single built-in `hash`. `add` sets all `hash_count` of those bit positions to `True`. `might_contain` checks whether *all* of those same positions are `True` using `all(...)` -- if even one bit is `False`, the item was definitely never added (that bit could only be `False` if nothing ever set it). But if all bits happen to be `True` -- possibly because *other* items' hashes happened to collide on the same positions -- `might_contain` returns `True` even for an item never added. That's the false positive, and it's structurally unavoidable, which is exactly what `false_positive_possible` documents.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `add` | O(k), k = `hash_count` -- fixed number of hash computations and bit writes | O(1) extra (mutates the existing array) |
| `might_contain` | O(k), short-circuits via `all()` on the first `False` bit found | O(1) extra |
| Overall filter | -- | O(m), m = `size` -- fixed at construction, independent of how many items are added |

The headline property is that space is **fixed at O(m) regardless of n** (the number of items added) -- unlike a hash table, which grows with the number of entries, a Bloom filter's memory footprint never changes after construction. The tradeoff is that the false-positive rate rises as more items are packed into that fixed space: for `size` m, `hash_count` k, and n items added, the expected false-positive rate is approximately `(1 - e^(-kn/m))^k`. This is why `hash_count` matters for correctness-of-behavior, not just speed: too few hash functions and unrelated items collide easily; too many and every `add` sets more bits per item, filling up the array faster and *also* raising the false-positive rate. Those two pressures balance at exactly `k = (m/n) * ln(2)` -- not a rule of thumb but the value calculus gives for minimizing that false-positive expression, at which point about half the bits are set and the rate simplifies to roughly `0.6185^(m/n)`. This fixed-parameter implementation leaves choosing `hash_count` to the caller rather than computing it automatically -- and note the formula depends on the n you *expect*: keep adding past the design n and the false-positive rate climbs steadily toward useless (a saturated filter with every bit set answers "maybe" to everything, while still never producing a false negative).

## Where You'll See This in the Real World

Google Chrome historically used a Bloom filter to check URLs against a local list of known-malicious sites before making a network request, only querying the full remote list on a "maybe" hit. Databases like Cassandra, HBase, and Bigtable use Bloom filters to avoid unnecessary disk reads -- checking a filter first to see if a key *might* be in a given on-disk file before actually reading it. Bitcoin's original lightweight ("SPV") clients used Bloom filters to let a node request only potentially-relevant transactions from peers without revealing exactly which addresses it cared about. Medium and Akamai have both written about using Bloom filters to avoid recommending already-seen content.

## Tradeoffs & Alternatives

Compared to a hash table (`11_hash_tables`) or a `set`, a Bloom filter trades away three things: exactness (false positives are possible), retrieval (it can only answer membership, never give you the original item or an associated value), and **deletion** -- you cannot remove an item, because clearing its bits might also clear bits that other items share, silently creating false negatives and breaking the one guarantee the structure lives on. (The standard workaround, the counting Bloom filter, replaces each bit with a small counter that increments on add and decrements on remove, buying deletion at several times the memory cost.) In exchange you get a dramatic space reduction that doesn't scale with n. Compared to `12_caches`'s `LRUCache`, which stores actual key-value pairs and evicts to stay bounded, a Bloom filter never stores the items at all -- just a shared bit pattern -- so it can represent membership in a far larger set using far less memory, but only ever answers yes/no, never "what was the value." If you need zero false positives, a Bloom filter is simply the wrong tool -- reach for an exact structure and accept the larger memory cost.

## A Bit of History

The Bloom filter is named for Burton Howard Bloom, who introduced it in a 1970 paper, "Space/Time Trade-offs in Hash Coding with Allowable Errors," written while working in industry rather than academia. It remained a relatively niche technique for decades before seeing a surge of adoption starting in the late 1990s and 2000s as networking and distributed-systems research found new uses for compact, probabilistic membership tests at internet scale.
''',
    "15_skip_lists": '''
## What Problem Does This Solve?

A sorted linked list gives you easy insertion but forces O(n) search -- you can't jump to the middle the way `02_binary_search` does on an array, because there's no random access. A balanced binary search tree (`06_binary_search_trees`) fixes that with O(log n) search, insert, and delete, but only if you actively rebalance it -- plain BST inserts can degrade to a linked list on sorted input. A skip list solves the same problem with a much simpler trick: build several linked lists stacked on top of the bottom one, where each higher list skips over more elements, so a search can "fly" across large chunks of the list at the top level and drop down to refine its position, instead of walking one node at a time.

## Core Idea

Every node in `SkipList` has a `forward` array of pointers, one per level it participates in -- `SkipNode.__init__` sizes that array to `level`. The number of levels a given node gets is decided once, at insertion time, by `random_level`: starting at level 1, it keeps flipping a coin (`rng.random() < probability`) and climbing a level on every "heads," capped at `max_level`. This is the whole mechanism -- there is no rebalancing step anywhere. `contains`, `insert`, and `delete` all use the same traversal pattern: start at `self.head`, walk right at the *current* top level (`self.level - 1`) as far as possible without overshooting `value`, then drop down a level and repeat, accumulating an `update` array of "the last node visited at each level" along the way. That `update` array is exactly where `insert` and `delete` splice a node's `forward` pointers in or out. Because roughly half of nodes at level `k` also appear at level `k+1` (a `probability=0.5` coin flip), each level up roughly halves how many nodes you'd have to visit -- the same halving intuition as binary search, but built from independent randomness instead of a sorted array's structure.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `contains` | O(log n) expected, O(n) worst case (unlucky level draws) | O(1) extra |
| `insert` | O(log n) expected, O(n) worst case | O(1) extra per node (its own `forward` array, sized by `random_level`) |
| `delete` | O(log n) expected, O(n) worst case | O(1) extra |
| Overall structure | -- | O(n) expected total across all levels (geometric falloff per level) |

These bounds are *expected*, not guaranteed, because they depend on `random_level` producing a roughly balanced level distribution. A run of bad luck -- every coin flip landing "tails" -- degrades the whole structure toward a single-level linked list with O(n) search. There is no worst-case guarantee the way a rigorously self-balancing tree provides; the guarantee here is only ever probabilistic. But it's worth being precise about how safe that gamble is, because it differs from the BST's failure mode in kind, not just degree: a plain BST degenerates whenever the *input* is sorted -- a common, natural workload an adversary doesn't even need to construct -- whereas a skip list's balance depends only on its own private coin flips, which no input ordering can influence. The bad case isn't just unlikely; the O(log n) bound holds *with high probability*, meaning the odds of meaningful degradation fall off polynomially in n -- for any realistically sized list, a badly unbalanced skip list is a lottery-jackpot event rather than something a user can trigger.

## Where You'll See This in the Real World

Redis uses skip lists internally to implement its sorted-set (`ZSET`) type, specifically because they're simpler to implement correctly and to make concurrent than a balanced tree while still supporting O(log n) range queries. LevelDB and RocksDB (and the MemTable inside many other LSM-tree-based storage engines) use skip lists to keep recently-written keys in sorted, searchable order in memory before they're flushed to disk. Lucene, the search library underlying Elasticsearch and Solr, has used skip-list-like structures to accelerate posting-list intersection.

## Tradeoffs & Alternatives

Skip lists and balanced binary search trees (`06_binary_search_trees`) solve the exact same problem -- ordered data with expected O(log n) search, insert, and delete -- but get there by different means: a BST family member like a red-black or AVL tree earns its balance guarantee through deterministic structural rules and rotations enforced on every insert, while a skip list earns *expected* balance for free from randomization, with no rotation logic at all. That makes skip lists noticeably simpler to implement and reason about correctly, at the cost of trading a hard worst-case guarantee for a probabilistic one. The simplicity pays off doubly under concurrency, which is why Redis and Java's `ConcurrentSkipListMap` chose skip lists: an insert touches only the few `forward` pointers recorded in its `update` array, leaving the rest of the structure readable throughout, whereas a tree rotation restructures whole subtrees at once -- forcing concurrent readers and writers to lock or coordinate around a much larger moving piece. Compared to a hash table (`11_hash_tables`), a skip list keeps elements in sorted order and supports range queries and "find the next larger element," which a hash table cannot do without a full scan -- the same ordered-vs-hashed tradeoff that shows up between BSTs and hash tables.

## A Bit of History

Skip lists were invented by William Pugh, who described them in a widely cited 1989 paper ("Skip Lists: A Probabilistic Alternative to Balanced Trees"), explicitly pitching them as an easier-to-implement substitute for balanced trees like AVL or red-black trees. Pugh's original motivation was pragmatic: balanced tree rebalancing logic is notoriously fiddly to implement correctly, and randomization sidesteps that complexity almost entirely.
''',
    "17_sorting_algorithms": '''
## What Problem Does This Solve?

`01_memory_arrays_strings` covers insertion sort, which is simple but O(n^2) -- fine for small or nearly-sorted lists, but it doesn't scale. Sorting a list of a million items with insertion sort means on the order of a trillion comparisons. Merge sort and quick sort both solve the same problem -- put a list in order -- using **divide and conquer**: break the problem into smaller pieces, solve each piece recursively, and combine the results, which gets the total work down to O(n log n) instead of O(n^2).

## Core Idea

`merge_sort` divides first and combines second: it recursively sorts the left and right halves independently (`values[:mid]` and `values[mid:]`), and only does real work in the `merge` step afterward, walking both sorted halves with two pointers (`i`, `j`) and always taking the smaller front element into `result`. Because ties (`left[i] <= right[j]`) always prefer the left half -- which came from *earlier* in the original list -- merge sort preserves the relative order of equal elements, making it **stable**. `quick_sort` does the opposite: it does the real work *before* recursing. `_partition` picks the last element (`arr[high]`) as the pivot and uses the Lomuto scheme to rearrange the array in place so everything less than or equal to the pivot ends up to its left and everything greater ends up to its right, then places the pivot at its final sorted index and recurses on the two sides independently. Because the partition step can move an equal element across the pivot, `quick_sort` is **not stable**.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `merge_sort` | O(n log n) always -- same on sorted, reverse-sorted, or random input | O(n) -- builds new lists at every level of recursion; not in-place |
| `quick_sort` (average) | O(n log n) | O(log n) recursion stack (average case, balanced splits) |
| `quick_sort` (worst case) | O(n^2) | O(n) recursion stack (worst case, one-sided splits) |

`quick_sort`'s worst case isn't a rare edge case to hand-wave past: because `_partition` always picks the *last* element as pivot, an **already-sorted** or **reverse-sorted** input (or an input where every element is equal) makes every partition maximally lopsided -- one side gets everything, the other gets nothing -- so the recursion never balances and degrades to O(n^2) time with O(n) stack depth. `merge_sort` has no such trap: its split point is always the array's midpoint regardless of the data's order, so its O(n log n) time is worst-case, not just average-case. That predictability is `merge_sort`'s main edge over `quick_sort`; `quick_sort`'s edge is that it sorts in place on its working copy with much smaller constant factors and no extra merge buffer.

## Where You'll See This in the Real World

Python's built-in `sorted()` and `list.sort()` use Timsort, a hybrid that borrows merge sort's stable merging (with runs detected in the real data) and is itself named for Tim Peters, who designed it for CPython. Java's `Arrays.sort()` uses a similar merge-based approach for objects specifically because it needs stability, while primitive arrays use a quicksort variant since stability doesn't matter for values with no attached identity. Database systems use external merge sort -- the same divide-and-merge idea, but with chunks that don't fit in memory -- to sort result sets larger than RAM.

## Tradeoffs & Alternatives

Merge sort and quick sort make the classic "guaranteed vs. typically-faster" tradeoff: merge sort's O(n log n) worst case and stability make it the safer default when input order is untrusted or adversarial, or when equal-element order must be preserved (sorting objects by one field while keeping ties in their original relative order). Quick sort's in-place partitioning avoids the O(n) auxiliary array merge sort needs, which usually makes it faster in practice on random data -- and not only from doing less allocation: partitioning sweeps the array sequentially in place, which is exactly the access pattern CPU caches reward, while merge sort keeps copying elements between buffers (see `00_big_o_and_measurement` on why the uniform cost model hides this). That speed comes at the cost of the O(n^2) worst case this implementation is vulnerable to on already-sorted input -- production quicksorts typically defend against exactly that with randomized or median-of-three pivot selection, which this implementation does not do. The other classic quicksort trap is duplicate-heavy data: Lomuto partitioning puts every element equal to the pivot on one side, so an all-equal array is maximally lopsided too -- the fix is **3-way partitioning** (Dijkstra's "Dutch national flag" scheme), which splits into less-than / equal / greater-than and recurses only on the outer two, making heavy-duplicate inputs *faster*, not pathological. Production sorts are also hybrids all the way down: like Timsort, quicksort implementations typically hand small sub-arrays to insertion sort (`01_memory_arrays_strings`), whose low overhead wins below a few dozen elements. Compared to heapsort (see `08_heaps_priority_queues`), which guarantees O(n log n) worst-case time and sorts in place with O(1) extra space, both merge sort and quick sort as implemented here use more memory (O(n) and O(log n) respectively) -- heapsort's tradeoff is that it's not stable and has weaker cache locality in practice.

## A Bit of History

Merge sort is widely credited to John von Neumann, commonly dated to 1945, making it one of the earliest algorithms designed specifically for electronic computers -- the exact year is the version most textbooks cite, though it's worth treating that precise date as a commonly repeated attribution rather than a fact verified from a surviving original document. Quicksort was invented by Tony Hoare in 1959 (while he was a student working on a machine-translation project) and published in 1961 as "Algorithm 64: Quicksort" -- Hoare's original partitioning scheme differs from the Lomuto scheme used in this module's implementation, which is a later, simpler-to-explain variant commonly attributed to Nico Lomuto and popularized through Jon Bentley's writing.
''',
    "18_greedy_dynamic_programming": '''
## What Problem Does This Solve?

Many optimization problems -- maximize value, minimize cost, minimize count -- are too large to brute-force by trying every combination. This module covers two different strategies for taming that search space. Greedy algorithms make the locally best choice at each step and never look back, hoping (and, for the right problems, provably guaranteeing) that a sequence of locally optimal choices adds up to a globally optimal answer. Dynamic programming instead breaks a problem into overlapping subproblems, solves each subproblem exactly once, and reuses those answers -- avoiding the exponential blowup of recomputing the same subproblem repeatedly, which is what a naive recursive brute force would do.

## Core Idea

`fractional_knapsack` is greedy: it ranks every item by value-per-weight (`value / weight`) and takes as much as possible of the best-ratio item first, then the next-best, and so on, taking a *fraction* of the last item that doesn't fully fit (`value * (remaining / weight)`) to exactly fill the remaining capacity. This greedy strategy is provably optimal specifically because items are divisible -- always taking the highest-density item first can never be beaten by any other order when partial items are allowed. `coin_change` is dynamic programming, and it solves a problem where greedy would not be safe (greedily grabbing the largest coin first can strand you with an impossible remainder for arbitrary coin systems). It builds a `dp` array where `dp[i]` holds the minimum number of coins needed to make amount `i`, seeded with `dp[0] = 0` and everything else at infinity. For each coin, it updates every reachable amount `i` from `coin` up to the target: `dp[i] = min(dp[i], dp[i - coin] + 1)`. By the time all coins have been considered for all amounts, `dp[amount]` holds the true minimum -- this is **tabulation** (building the table bottom-up, smallest amounts first), and it works because the best way to make amount `i` only depends on already-solved smaller amounts. The same algorithm has a top-down twin, **memoization**: write the naive recursion (`best(i) = 1 + min(best(i - coin) for each coin)`), then cache each result the first time it's computed so repeated subproblems are answered from the cache -- in Python, often literally just `@functools.lru_cache` (see `12_caches`) on the recursive function. Both fill in the same set of subproblem answers; tabulation visits all of them in a fixed order with no recursion overhead, while memoization only visits subproblems the top-level question actually reaches, at the cost of recursion depth (`03_recursion_and_invariants`).

## Complexity

| Function | Time | Space |
|---|---|---|
| `fractional_knapsack` | O(n log n), dominated by sorting items by ratio | O(n) for the sorted copy |
| `coin_change` | O(coins x amount) | O(amount) for the `dp` array |

`coin_change`'s O(coins x amount) time bound is worth naming explicitly as **pseudo-polynomial**: it scales with the numeric *value* of `amount`, not with the size of its input representation (the number of bits needed to write `amount` down). An amount of one billion makes this loop run a billion times per coin, even though "one billion" is a tiny input to type -- this is why coin change and similar DP formulations can look fast in complexity notation but still be impractical for large numeric inputs, unlike genuinely polynomial algorithms such as merge sort (`17_sorting_algorithms`).

## Where You'll See This in the Real World

Greedy algorithms power Huffman coding (optimal prefix-free compression, building a tree by always merging the two lowest-frequency nodes) and job-scheduling heuristics; Dijkstra's and Prim's algorithms (`16_graphs`) are also greedy at their core, always expanding the cheapest known frontier option. Dynamic programming underlies `diff`/`git diff` and DNA sequence alignment (both solved via edit-distance DP), text justification in typesetting engines, and the actual 0/1 knapsack problem (the non-fractional version, unlike `fractional_knapsack` here) that shows up in resource-allocation and budgeting tools.

## Tradeoffs & Alternatives

Greedy algorithms are fast and simple but only correct for problems with the right mathematical structure (formally, exhibiting "optimal substructure" plus a "greedy-choice property") -- fractional knapsack has that structure, but the 0/1 knapsack variant (items can't be split) does not, and greedily taking the best ratio first can give a suboptimal or outright wrong answer there, which is exactly why 0/1 knapsack needs dynamic programming instead. Dynamic programming is more broadly applicable and always correct when subproblems overlap and the problem has optimal substructure, but it costs more time and space than greedy when greedy happens to be valid -- there's no reason to build a DP table for fractional knapsack when the greedy sort-and-take approach is both simpler and asymptotically cheaper. A practical test for whether DP applies at all: can you state the optimal answer for the full problem purely in terms of optimal answers to smaller instances of the *same* problem ("the fewest coins for amount `i` is one coin plus the fewest coins for some smaller amount")? If writing that sentence forces you to smuggle in extra information about *how* the smaller answers were reached, the substructure isn't there. DP tables also often shrink: when `dp[i]` only depends on the previous row of a 2-D table (as in classic 0/1 knapsack), keeping just that one row -- a "rolling array" -- cuts space from O(n x W) to O(W) without changing the time bound.

## A Bit of History

The term "dynamic programming" was coined by Richard Bellman in the 1950s while he worked at RAND Corporation; by his own later account, he chose the word "programming" partly to make the work sound impressive to a research-funding audience wary of anything labeled "mathematics." Greedy algorithms as a named strategy don't trace to one inventor or paper -- the idea of "make the locally best choice" is closer to a general algorithm-design pattern that different researchers formalized and applied to different problems (matroid theory later gave a rigorous account of exactly when greedy provably works), so it's fairer to describe greedy's history as gradual formalization rather than a single origin point.
''',
    "19_disjoint_set_union": '''
## What Problem Does This Solve?

Some problems boil down to a repeated question: "are these two things already connected, directly or indirectly?" You could answer that by running BFS or DFS (`16_graphs`) from scratch every time, but that's wasteful when you're asking the question over and over as a graph is being built up edge by edge. A disjoint set union (DSU, also called union-find) solves this by maintaining a collection of non-overlapping groups and answering "same group?" and "merge these two groups" both in close to constant time, without ever needing to re-traverse the whole structure.

## Core Idea

`DSU` represents each group as a tree, where `self.parent[x]` points toward that tree's root, and a root is its own parent. `find(x)` walks up parent pointers until it hits a root, and `union(x, y)` merges two elements' groups by attaching one tree's root under the other's. Two optimizations, both present in this implementation, are what make it fast. First, **path compression**: `find`'s line `self.parent[x] = self.find(self.parent[x])` doesn't just return the root -- it rewrites `x`'s parent to point *directly* at the root on the way back up the recursion, so every future `find` on `x` (or on any node visited along that path) is a single hop. Second, **union by rank**: `union` doesn't arbitrarily pick which root becomes the new parent -- it uses `self.rank` (an upper bound on tree height) to always attach the shorter tree under the taller one's root, which keeps trees from growing tall in the first place. (An equally valid variant, **union by size**, attaches the tree with fewer *nodes* under the larger one -- same near-constant bound, and the size counts are sometimes useful in their own right, e.g. "how big is this connected component?") `kruskal_mst` puts both to work: sort every edge by weight, then walk edges cheapest-first, using `union` as a cycle check -- `union` returns `False` exactly when both endpoints are already in the same group, meaning adding that edge would create a cycle, so it's skipped.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `find` | O(alpha(n)) amortized -- near-constant in practice, over a long sequence of operations | O(1) extra (recursion depth shrinks as paths compress) |
| `union` | O(alpha(n)) amortized (dominated by two `find` calls) | O(1) extra |
| `kruskal_mst` | O(E log E) for the edge sort, plus O(E * alpha(V)) for the union-find operations | O(V + E) |

The near-constant `alpha(n)` bound (the inverse Ackermann function, which grows so slowly it's under 5 for any input size that could ever exist in practice) only holds because *both* optimizations are present together -- path compression alone or union by rank alone each give a weaker O(log n) amortized bound. It's also specifically an **amortized** guarantee over a sequence of operations, not a per-call promise: a single early `find` on a freshly built, uncompressed tree can still cost O(tree height) before compression flattens things out for everyone who queries that path afterward. For `kruskal_mst`, the O(E log E) edge sort dominates the total runtime -- the union-find work is comparatively free.

## Where You'll See This in the Real World

Kruskal's minimum spanning tree algorithm (built directly on `DSU` here) is used in network design problems -- laying the cheapest possible cable, pipe, or road network that connects every location, the same real-world use case described for Prim's algorithm in `16_graphs`. Compilers and image-processing libraries use union-find for connected-component labeling -- grouping pixels of the same region in a segmented image, or grouping variables that must share a register. Version control and distributed systems use union-find-like structures to track which nodes belong to the same cluster or partition after a sequence of merge operations.

## Tradeoffs & Alternatives

For "is everything connected?" or "find all connected components," BFS/DFS from `16_graphs` and DSU can answer the same underlying question, but DSU is the right tool specifically when edges (or unions) arrive incrementally over time and you need fast repeated connectivity checks between arbitrary pairs -- rerunning a full BFS/DFS after every new edge would be far more expensive. DSU's core limitation is that it only answers "are these connected?", not "what is the path between them?" -- if you need the actual path or its weight, a graph traversal or Dijkstra (`16_graphs`) is still required. Compared to Prim's MST algorithm (`16_graphs`, heap-based, grows a single tree from a start node), Kruskal's approach via DSU tends to win on sparse graphs where the edge sort is cheap relative to the vertex count, while Prim tends to win on dense graphs.

## A Bit of History

The union-find data structure and its path-compression optimization were developed and analyzed by multiple researchers through the 1960s and 1970s; the tight near-constant amortized bound most textbooks cite is due to Robert Tarjan's 1975 analysis, which proved the inverse-Ackermann-function bound for the combination of path compression and union by rank. Joseph Kruskal published his minimum spanning tree algorithm in 1956, making it one of the earliest results in what would become graph algorithm theory, predating the union-find optimizations that later made it fast in practice.
''',
    "20_capstone_tradeoffs": '''
## What Problem Does This Solve?

Every module in this curriculum teaches one data structure or algorithm in isolation, each with its own strong points. The real skill this course is building toward isn't memorizing any single structure -- it's the judgment to look at a workload (what operations happen, how often, at what scale, with what constraints) and pick the right tool for it, the same way a carpenter chooses a tool for a job rather than owning one tool and forcing every job to fit it. This capstone module solves a meta-problem: given a description of what a system needs to do, which structure from everything covered so far actually fits?

## Core Idea

`recommend_structure` encodes decision rules as a sequence of workload questions, checked in priority order: does the workload need approximate membership testing at huge scale (`bloom_filter`, see `14_bloom_filters`)? Lots of prefix queries, like autocomplete (`trie`, see `07_tries`)? A bounded capacity with eviction (`lru_cache`, see `12_caches`)? Ordered iteration (`binary_search_tree`, see `06_binary_search_trees`)? If none of those specific needs apply, it falls back to the general-purpose default, a `hash_table` (see `11_hash_tables`). The point isn't that this exact if/elif chain is the final word -- it's a worked example of how to *reason* about the tradeoff space: start from what the workload actually requires, and let that narrow the field, rather than starting from a favorite structure and hoping it fits. `amortized_append_cost` illustrates the companion idea from `11_hash_tables`'s resizing and Python's own `list.append`: individual operations can vary wildly in cost (most are cheap, occasional resizes are expensive), but what matters for planning is the *average* cost per operation over a long sequence -- computed here as total work (`appends + sum(resize_costs)`) divided by the number of appends.

## Complexity

| Function | Time | Space |
|---|---|---|
| `recommend_structure` | O(1) -- a fixed sequence of dictionary lookups and comparisons | O(1) |
| `amortized_append_cost` | O(k), where k is `len(resize_costs)`, from summing the resize cost list | O(1) extra |

Neither function is complex on its own -- the complexity this module is actually teaching lives in the structures it chooses *between*, not in this glue code.

## Where You'll See This in the Real World

This is the daily work of choosing infrastructure: should a lookup service use a hash table (`11_hash_tables`) or a B-tree-backed database index (`13_b_trees`) depending on whether range queries matter? Should a cache layer be a plain hash table or an LRU cache (`12_caches`) when memory is bounded and eviction matters? Should a search feature use a trie (`07_tries`) for prefix matching or a hash table for exact lookups? Should a large-scale deduplication system use a bloom filter (`14_bloom_filters`) to cheaply rule out most non-matches before paying for an expensive exact check? Should a sorted, concurrently-updated index use a skip list (`15_skip_lists`) or a balanced tree (`06_binary_search_trees`)? Every real system design conversation about "what should we use to store/look up X" is this same exercise, just with production constraints (memory budget, latency SLAs, write frequency, team familiarity) layered on top.

## Tradeoffs & Alternatives

The honest lesson of this module is that there usually isn't one "best" structure -- there's a best structure *for a specific workload*, and workloads change. A structure chosen for read-heavy, rarely-updated data (favoring a sorted array with binary search, `02_binary_search`) can become the wrong choice if writes suddenly dominate (favoring a hash table or balanced tree instead). Real workloads also routinely demand *two* things at once -- fast exact lookup *and* ordered iteration, say -- that no single structure on the decision tree provides, and the answer there is usually **composition** rather than compromise: `12_caches`'s LRU cache is exactly that move, a hash table welded to a linked list so each supplies what the other lacks, and a database that keeps both a B-tree index and a hash index over the same table is making the same play at larger scale. And when the decision tree's answer isn't obvious, measure before committing: a back-of-envelope estimate of n often settles the question by itself (at n = 100, everything is fast -- see `02_binary_search` on tiny-input constant factors), and past that, profiling the *actual* mix of operations beats reasoning from the workload you assume you have. Amortized analysis is itself a tradeoff in how you reason about cost: it's the right lens when you care about total throughput over many operations, but it can hide an unacceptable worst-case latency spike on any *individual* operation -- a hash table resize or a dynamic array growth is cheap on average but can be the one slow request a latency-sensitive system can't tolerate, which is why some systems deliberately pre-size structures or use incremental resizing to avoid that spike entirely.

## A Bit of History

Unlike the other modules in this curriculum, this one doesn't trace back to a single named algorithm or a single paper -- it's a synthesis of judgment calls that the field has accumulated gradually as computer science matured from "does an algorithm exist" to "which practical algorithm fits this constraint." Big O notation itself, the shared vocabulary this whole comparison depends on, traces to mathematician Paul Bachmann's late-19th-century notation, later popularized for algorithm analysis by Donald Knuth starting in the late 1960s -- but the discipline of workload-driven structure selection this module teaches is best understood as accumulated engineering practice rather than a single historical milestone.
''',
}


def _module_nav_html(current_slug: str) -> str:
    links = "".join(
        '<a href="/m-{slug}" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;'
        'border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;'
        '{style}">{index:02d}. {title}</a>'.format(
            slug=slug,
            index=index,
            title=title,
            style=(
                "background:#dbeafe;color:#1e3a8a;font-weight:700;"
                if slug == current_slug
                else "color:#374151;"
            ),
        )
        for index, (slug, title, _summary) in enumerate(MODULES)
    )
    style = (
        "<style>"
        ".module-nav-sidebar {"
        "position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);"
        "overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;"
        "font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;"
        "}"
        ".module-nav-sidebar:hover {"
        "width:220px;overflow-y:auto;"
        "}"
        ".module-nav-handle {"
        "writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;"
        "font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;"
        "white-space:nowrap;"
        "}"
        ".module-nav-sidebar:hover .module-nav-handle { display: none; }"
        ".module-nav-links { display: none; padding: 0.75rem 0.6rem; }"
        ".module-nav-sidebar:hover .module-nav-links { display: block; }"
        "@media (max-width: 900px) { .module-nav-sidebar { display: none; } }"
        "</style>"
    )
    return (
        f"{style}"
        '<div class="module-nav-sidebar">'
        '<div class="module-nav-handle">&#9776; MODULES</div>'
        '<div class="module-nav-links">'
        '<a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;'
        'font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a>'
        f"{links}"
        "</div>"
        "</div>"
    )


def notebook(slug: str, title: str, summary: str, *, guide: bool) -> str:
    if guide:
        instructions_body = (
            f"# {title}\n\n"
            f"This notebook covers {summary}.\n\n"
            "## Learning Goals\n"
            f"- Explain {summary}.\n"
            "- Implement the core operations in Python without relying on Python's built-in high-level equivalent.\n"
            "- Describe the runtime and memory tradeoffs of the implementation.\n"
            "- Use the tests as a correctness contract before checking the full solution.\n\n"
            "## Suggested Workflow\n"
            "1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.\n"
            "2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.\n"
            "3. Run the local tests against your file:\n"
            f"   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/{slug}/tests`\n"
            "4. Check **Code** below to see your file's current state without leaving the browser.\n"
            "5. Only after a working attempt, open the reference solution linked from the Code tab."
        )
        instructions_cell = (
            "@app.cell\n"
            "def _(mo):\n"
            f'    instructions = mo.md("""\n{instructions_body}\n""")\n'
            "    return (instructions,)\n\n\n"
        )

        code_cell = (
            "@app.cell\n"
            "def _(mo):\n"
            '    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()\n'
            "    code_tab = mo.md(\n"
            '        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "\n'
            '        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\\n\\n"\n'
            '        "```python\\n" + exercise_source + "\\n```\\n\\n"\n'
            f'        "[View the reference solution](/m-{slug}-solution)"\n'
            "    )\n"
            "    return (code_tab,)\n\n\n"
        )

        background_body = BACKGROUND.get(
            slug,
            "_Background content coming soon for this module._",
        )
        background_cell = (
            "@app.cell\n"
            "def _(mo):\n"
            f'    background = mo.md("""\n{background_body}\n""")\n'
            "    return (background,)\n\n\n"
        )

        visualize_cells = VISUALIZE.get(
            slug,
            (
                "@app.cell\n"
                "def _(mo):\n"
                '    visualize_tab = mo.md("_Visualization coming soon for this module._")\n'
                "    return (visualize_tab,)\n"
            ),
        ).strip("\n") + "\n\n\n"

        tabs_cell = (
            "@app.cell\n"
            "def _(mo, instructions, background, visualize_tab, code_tab):\n"
            '    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})\n'
            "    return\n\n\n"
        )

        body = f"{instructions_cell}{background_cell}{code_cell}{visualize_cells}{tabs_cell}"
    else:
        body = (
            "@app.cell\n"
            "def _(mo):\n"
            f'    mo.md("""\n# {title} — Reference Solution\n\n'
            f"[Back to guide](/m-{slug})\n"
            '""")\n'
            "    return\n\n\n"
            "@app.cell\n"
            "def _(mo):\n"
            '    solution_source = (mo.notebook_dir() / "solution_impl.py").read_text()\n'
            '    mo.md("## Reference Implementation\\n\\n```python\\n" + solution_source + "\\n```")\n'
            "    return\n\n\n"
        )

    nav_cell = (
        "@app.cell\n"
        "def _(mo):\n"
        f"    mo.Html({_module_nav_html(slug)!r})\n"
        "    return\n\n\n"
    )
    body += nav_cell

    return (
        f'"""marimo notebook for {title}."""\n\n'
        "import marimo\n\n"
        '__generated_with = "0.23.8"\n'
        'app = marimo.App(width="medium")\n\n'
        "@app.cell\n"
        "def _():\n"
        "    import marimo as mo\n"
        "    return (mo,)\n\n\n"
        f"{body}"
        'if __name__ == "__main__":\n'
        "    app.run()\n"
    )


def home_page() -> str:
    cards = "".join(
        f'<a href="/m-{slug}" style="display:block;padding:1rem 1.25rem;margin-bottom:0.75rem;'
        'border:1px solid #2a2e3a;border-radius:6px;text-decoration:none;color:inherit;">'
        f'<div style="font-size:0.75rem;color:#6b7280;text-transform:uppercase;">Module {index:02d}</div>'
        f'<h2 style="margin:0.25rem 0;font-size:1.1rem;">{title}</h2>'
        f'<p style="margin:0;color:#9ca3af;font-size:0.9rem;">{summary}</p>'
        "</a>"
        for index, (slug, title, summary) in enumerate(MODULES)
    )
    html = (
        '<div style="max-width:760px;margin:2rem auto;font-family:monospace;">'
        "<h1>Computer Science Algorithms and Data Structures</h1>"
        '<p style="color:#6b7280;">Click a module to open its interactive guide.</p>'
        f"{cards}"
        "</div>"
    )
    return (
        '"""marimo notebook -- curriculum landing page (generated by scripts/scaffold_curriculum.py)."""\n\n'
        "import marimo\n\n"
        '__generated_with = "0.23.8"\n'
        'app = marimo.App(width="medium")\n\n'
        "@app.cell\n"
        "def _():\n"
        "    import marimo as mo\n"
        "    return (mo,)\n\n\n"
        "@app.cell\n"
        "def _(mo):\n"
        f"    mo.Html({html!r})\n"
        "    return\n\n\n"
        'if __name__ == "__main__":\n'
        "    app.run()\n"
    )


def serve_script() -> str:
    mounts = "\n".join(
        f'    .with_app(path="/m-{slug}", root="modules/{slug}/guide.py")\n'
        f'    .with_app(path="/m-{slug}-solution", root="modules/{slug}/solution.py")'
        for slug, _title, _summary in MODULES
    )
    return (
        '"""ASGI server mounting the landing page and every module guide/solution.\n\n'
        "Generated by scripts/scaffold_curriculum.py. Run with: uv run python serve.py\n"
        '"""\n\n'
        "import uvicorn\n"
        "import marimo\n\n"
        "builder = (\n"
        "    marimo.create_asgi_app()\n"
        '    .with_app(path="/", root="home.py")\n'
        f"{mounts}\n"
        ")\n"
        "app = builder.build()\n\n"
        'if __name__ == "__main__":\n'
        '    uvicorn.run(app, host="127.0.0.1", port=8000)\n'
    )


def module_readme(index: int, title: str, summary: str) -> str:
    slug = MODULES[index][0]
    readme = dedent(f'''
        # {title}

        ## Learning Goals
        - Explain {summary}.
        - Implement the core operations in Python without relying on Python's built-in high-level equivalent.
        - Describe the runtime and memory tradeoffs of the implementation.
        - Use the tests as a correctness contract before checking the full solution.

        ## How to Use This Module
        1. Open `guide.py` with `uv run marimo edit modules/{slug}/guide.py`.
        2. Open `exercise_impl.py` in your IDE or text editor.
        3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
        4. Compare with `solution.py` only after you have a working attempt.
        5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/{slug}/tests`.
        6. Run `uv run pytest modules/{slug}/tests` to verify the reference solution.
    ''').lstrip()

    # BACKGROUND content starts at column 0 -- interpolating it inside the
    # dedent(f'''...''') calls above/below would collapse their common-prefix
    # calculation to zero and leave the whole template indented. Splice it in
    # as flat text between two independently-dedented blocks instead.
    background_body = BACKGROUND.get(
        slug,
        "_Background content coming soon for this module._",
    ).strip("\n")
    readme += f"\n## Background\n\n{background_body}\n\n"

    readme += dedent('''
        ## Key Concepts
        This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
        - The shape of the data in memory.
        - The invariant that must stay true after every operation.
        - Best, average, and worst-case behavior when those differ.
        - What workload would make this structure the right or wrong choice.
    ''').lstrip()

    return readme


def test_file(module: str, test_body: str) -> str:
    return (
        "import importlib.util\n"
        "import os\n"
        "import sys\n"
        "from pathlib import Path\n\n"
        "import pytest\n\n\n"
        "@pytest.fixture()\n"
        "def solution():\n"
        '    target = os.environ.get("MODULE_UNDER_TEST", "solution_impl")\n'
        '    if target in {"exercise", "student"}:\n'
        '        target = "exercise_impl"\n'
        '    if target not in {"solution_impl", "exercise_impl"}:\n'
        '        raise ValueError("MODULE_UNDER_TEST must be solution_impl or exercise_impl")\n'
        '    path = Path(__file__).resolve().parents[1] / f"{target}.py"\n'
        f'    spec = importlib.util.spec_from_file_location("{module}_" + target, path)\n'
        "    module = importlib.util.module_from_spec(spec)\n"
        "    assert spec.loader is not None\n"
        "    sys.modules[spec.name] = module\n"
        "    spec.loader.exec_module(module)\n"
        "    return module\n\n\n"
        f"{test_body.strip()}\n"
    )


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


class StubTransformer(ast.NodeTransformer):
    def visit_FunctionDef(self, node: ast.FunctionDef) -> ast.FunctionDef:
        node.body = [
            ast.Expr(
                ast.Constant(
                    f"TODO: implement {node.name}. Check solution_impl.py after trying it yourself."
                )
            ),
            ast.Raise(
                exc=ast.Call(
                    func=ast.Name(id="NotImplementedError", ctx=ast.Load()),
                    args=[ast.Constant(f"TODO: implement {node.name}")],
                    keywords=[],
                ),
                cause=None,
            ),
        ]
        return node


def make_exercise_impl(title: str, solution_code: str) -> str:
    tree = ast.parse(solution_code)
    tree = StubTransformer().visit(tree)
    ast.fix_missing_locations(tree)
    return (
        "# ruff: noqa: F401\n"
        f'"""Student exercises for {title}.\n\n'
        "Fill in the TODO bodies, then run this module's tests with:\n"
        "MODULE_UNDER_TEST=exercise_impl uv run pytest <this-module>/tests\n"
        '"""\n\n'
        f"{ast.unparse(tree)}\n"
    )


def main() -> None:
    for cache_dir in ROOT.glob("modules/**/__pycache__"):
        shutil.rmtree(cache_dir)
    for init_file in ROOT.glob("modules/**/tests/__init__.py"):
        init_file.unlink()

    write(ROOT / ".gitignore", dedent('''
        .DS_Store
        Thumbs.db
        .venv/
        venv/
        __pycache__/
        *.pyc
        *.pyo
        *.pyd
        .pytest_cache/
        .ruff_cache/
        .marimo/
        __marimo__/
        **/__marimo__/
        .vscode/
        .idea/
        .claude/settings.local.json
        dist/
        sources/*.pdf
    ''').lstrip())
    write(ROOT / "pyproject.toml", dedent('''
        [project]
        name = "compsci-algos-datastructs"
        version = "0.1.0"
        description = "A marimo-based Python learning guide for computer science algorithms and data structures."
        readme = "README.md"
        requires-python = ">=3.11"
        dependencies = [
          "marimo>=0.20.0",
          "uvicorn>=0.30.0",
        ]

        [build-system]
        requires = ["hatchling"]
        build-backend = "hatchling.build"

        [tool.hatch.build.targets.wheel]
        packages = ["shared"]

        [dependency-groups]
        dev = [
          "pytest>=8.0",
          "ruff>=0.8.0",
        ]

        [tool.pytest.ini_options]
        testpaths = ["modules"]
        python_files = ["test_*.py"]
        addopts = ["--import-mode=importlib"]

        [tool.ruff]
        line-length = 100
    ''').lstrip())
    write(ROOT / "README.md", dedent('''
        # Computer Science Algorithms and Data Structures in Python

        This project is a marimo-based learning guide for Python-ready beginners who want to learn core computer science and data structure concepts through executable notebooks.

        The curriculum follows the concept sequence of `sources/datastructuresthefunway.pdf` and adds a few prerequisite and capstone modules for Big O, recursion, invariants, testing, and tradeoff analysis. The writing and exercises in this repository are original.

        ## Setup

        ```bash
        uv sync
        ```

        ## Browser Hub

        One command opens every lesson in the browser: a landing page linking to all 21
        modules, each with Instructions / Visualize / Code tabs.

        ```bash
        uv run python serve.py
        # open http://localhost:8000
        ```

        Use your IDE or text editor for the student implementation file alongside the browser:

        ```bash
        # In your editor, implement TODOs in:
        # modules/02_binary_search/exercise_impl.py
        MODULE_UNDER_TEST=exercise_impl uv run pytest modules/02_binary_search/tests
        uv run pytest modules/02_binary_search/tests
        ```

        The Instructions tab explains the concept, the Visualize tab steps through the
        algorithm on sample data, and the Code tab shows your current `exercise_impl.py`
        with a link to the reference solution. The `exercise_impl.py` file is where students
        write code. The tests can target the student file or the reference solution.

        Prefer editing notebooks directly instead of the browser hub? Each module's
        `guide.py` and `solution.py` also run standalone: `uv run marimo edit
        modules/02_binary_search/guide.py`.

        ## Curriculum

    ''').lstrip() + "".join(
        f"{index + 1}. {title} (`modules/{slug}`)\n"
        for index, (slug, title, _summary) in enumerate(MODULES)
    ))
    write(ROOT / "shared" / "__init__.py", '"""Shared helpers for learning notebooks."""\n')
    write(ROOT / "shared" / "assertions.py", dedent('''
        def check_equal(actual, expected):
            """Return a small structured result for notebook-friendly checks."""
            return {
                "passed": actual == expected,
                "actual": actual,
                "expected": expected,
            }
    ''').lstrip())
    write(ROOT / "shared" / "timing.py", dedent('''
        from time import perf_counter


        def time_call(function, *args, repeats=1, **kwargs):
            """Return the average runtime in seconds for a callable."""
            start = perf_counter()
            result = None
            for _ in range(repeats):
                result = function(*args, **kwargs)
            elapsed = perf_counter() - start
            return result, elapsed / repeats
    ''').lstrip())
    write(ROOT / "shared" / "visual_helpers.py", dedent('''
        def arrows(values):
            """Represent a sequence as a simple arrow chain."""
            return " -> ".join(str(value) for value in values)
    ''').lstrip())

    for index, (slug, title, summary) in enumerate(MODULES):
        base = ROOT / "modules" / slug
        solution = SOLUTION_IMPL[slug]
        write(base / "README.md", module_readme(index, title, summary))
        write(base / "guide.py", notebook(slug, title, summary, guide=True))
        write(base / "exercise_impl.py", make_exercise_impl(title, solution))
        write(base / "solution_impl.py", f'"""Reference implementation for {title}."""\n\n{solution.strip()}\n')
        write(base / "solution.py", notebook(slug, title, summary, guide=False))
        write(base / "tests" / "test_solution.py", test_file(slug, TESTS[slug]))

    write(ROOT / "home.py", home_page())
    write(ROOT / "serve.py", serve_script())


if __name__ == "__main__":
    main()
