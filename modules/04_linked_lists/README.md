# Linked Lists

## Learning Goals
- Explain nodes, references, singly linked lists, and local pointer updates.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/04_linked_lists/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/04_linked_lists/tests`.
6. Run `uv run pytest modules/04_linked_lists/tests` to verify the reference solution.

## Background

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

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
