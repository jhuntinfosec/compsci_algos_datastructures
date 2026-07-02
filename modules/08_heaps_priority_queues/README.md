# Heaps and Priority Queues

## Learning Goals
- Explain heap invariants, push/pop, priority queues, and heapsort.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/08_heaps_priority_queues/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/08_heaps_priority_queues/tests`.
6. Run `uv run pytest modules/08_heaps_priority_queues/tests` to verify the reference solution.

## Background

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

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
