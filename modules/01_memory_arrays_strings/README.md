# Memory, Arrays, and Strings

## Learning Goals
- Explain references, arrays/lists, strings, and insertion sort.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/01_memory_arrays_strings/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/01_memory_arrays_strings/tests`.
6. Run `uv run pytest modules/01_memory_arrays_strings/tests` to verify the reference solution.

## Background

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

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
