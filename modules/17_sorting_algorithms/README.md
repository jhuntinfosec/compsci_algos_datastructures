# Sorting Algorithms

## Learning Goals
- Explain divide-and-conquer, Merge Sort, Quick Sort, pivot choices, stability, and recursion tree.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/17_sorting_algorithms/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/17_sorting_algorithms/tests`.
6. Run `uv run pytest modules/17_sorting_algorithms/tests` to verify the reference solution.

## Background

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

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
