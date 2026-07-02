# B-Trees

## Learning Goals
- Explain multi-key search trees, node splitting, and disk-friendly branching.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/13_b_trees/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/13_b_trees/tests`.
6. Run `uv run pytest modules/13_b_trees/tests` to verify the reference solution.

## Background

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

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
