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


def notebook(solution_code: str, title: str, summary: str, *, guide: bool) -> str:
    if guide:
        exercise_cell = (
            "@app.cell\n"
            "def _():\n"
            "    import inspect\n"
            "    import exercise_impl\n\n"
            "    exercise_source = inspect.getsource(exercise_impl)\n"
            "    return exercise_impl, exercise_source\n\n\n"
            "@app.cell\n"
            "def _(mo, exercise_source):\n"
            "    mo.md(\"## Student Exercise File\\n\\n`exercise_impl.py` is shown below for reference. Edit that file in your IDE or text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\\n\\n```python\\n\" + exercise_source + \"\\n```\")\n"
            "    return\n\n\n"
        )
        solution_cell = ""
    else:
        exercise_cell = (
            "@app.cell\n"
            "def _():\n"
            "    import inspect\n"
            "    import solution_impl\n\n"
            "    solution_source = inspect.getsource(solution_impl)\n"
            "    return solution_impl, solution_source\n\n\n"
        )
        solution_cell = (
            "@app.cell\n"
            "def _(mo, solution_source):\n"
            "    mo.md(\"## Reference Implementation\\n\\n```python\\n\" + solution_source + \"\\n```\")\n"
            "    return\n\n\n"
        )

    note = (
        "Edit `exercise_impl.py`, run the tests against it, then compare against `solution.py`."
        if guide
        else "This solution notebook contains one complete reference implementation."
    )
    return (
        f'"""marimo notebook for {title}."""\n\n'
        "import marimo\n\n"
        '__generated_with = "0.20.0"\n'
        'app = marimo.App(width="medium")\n\n'
        "@app.cell\n"
        "def _():\n"
        "    import marimo as mo\n"
        "    return (mo,)\n\n\n"
        "@app.cell\n"
        "def _(mo):\n"
        f'    mo.md("""\n'
        f"# {title}\n\n"
        f"This notebook covers {summary}.\n\n"
        f"{note}\n\n"
        "Suggested workflow:\n"
        "1. Keep this marimo guide open for context and examples.\n"
        "2. Open `exercise_impl.py` in your IDE or text editor.\n"
        "3. Fill in one TODO at a time, then run the local tests against your exercise file.\n"
        '""")\n'
        "    return\n\n\n"
        f"{exercise_cell}"
        f"{solution_cell}"
        'if __name__ == "__main__":\n'
        "    app.run()\n"
    )


def module_readme(index: int, title: str, summary: str) -> str:
    slug = MODULES[index][0]
    return dedent(f'''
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

        ## Key Concepts
        This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
        - The shape of the data in memory.
        - The invariant that must stay true after every operation.
        - Best, average, and worst-case behavior when those differ.
        - What workload would make this structure the right or wrong choice.
    ''').lstrip()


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
        ]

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

        ## Work Through a Module

        Use marimo for the lesson and your IDE or text editor for the student implementation file.

        ```bash
        uv run marimo edit modules/02_binary_search/guide.py
        # In your editor, implement TODOs in:
        # modules/02_binary_search/exercise_impl.py
        MODULE_UNDER_TEST=exercise_impl uv run pytest modules/02_binary_search/tests
        uv run marimo run modules/02_binary_search/solution.py
        uv run pytest modules/02_binary_search/tests
        ```

        The marimo guide explains and visualizes the concept. The `exercise_impl.py` file is where students write code. The tests can target the student file or the reference solution.

        ## Curriculum

        1. Big O and Measurement
        2. Memory, Arrays, and Strings
        3. Binary Search
        4. Recursion and Invariants
        5. Linked Lists
        6. Stacks and Queues
        7. Binary Search Trees
        8. Tries
        9. Heaps and Priority Queues
        10. Grids and Spatial Search
        11. Spatial Trees
        12. Hash Tables
        13. Caches
        14. B-Trees
        15. Bloom Filters
        16. Skip Lists
        17. Graphs
        18. Capstone: Data Structure Tradeoffs
    ''').lstrip())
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
        write(base / "guide.py", notebook(solution, title, summary, guide=True))
        write(base / "exercise_impl.py", make_exercise_impl(title, solution))
        write(base / "solution_impl.py", f'"""Reference implementation for {title}."""\n\n{solution.strip()}\n')
        write(base / "solution.py", notebook(solution, title, summary, guide=False))
        write(base / "tests" / "test_solution.py", test_file(slug, TESTS[slug]))


if __name__ == "__main__":
    main()
