# Skip Lists

## Learning Goals
- Explain randomized levels, fast search, insertion, and deletion.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/15_skip_lists/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/15_skip_lists/tests`.
6. Run `uv run pytest modules/15_skip_lists/tests` to verify the reference solution.

## Background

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

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
