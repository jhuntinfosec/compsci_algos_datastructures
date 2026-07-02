# Stacks and Queues

## Learning Goals
- Explain LIFO/FIFO APIs, array implementations, DFS, and BFS.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/05_stacks_and_queues/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/05_stacks_and_queues/tests`.
6. Run `uv run pytest modules/05_stacks_and_queues/tests` to verify the reference solution.

## Background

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

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
