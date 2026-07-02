# Binary Search

## Learning Goals
- Explain linear scan, binary search, missing values, and boundary conditions.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/02_binary_search/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/02_binary_search/tests`.
6. Run `uv run pytest modules/02_binary_search/tests` to verify the reference solution.

## Background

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

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
