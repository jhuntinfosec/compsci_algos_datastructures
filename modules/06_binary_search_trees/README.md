# Binary Search Trees

## Learning Goals
- Explain ordered trees, search, insert, traversal, and balance risks.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/06_binary_search_trees/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/06_binary_search_trees/tests`.
6. Run `uv run pytest modules/06_binary_search_trees/tests` to verify the reference solution.

## Background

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

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
