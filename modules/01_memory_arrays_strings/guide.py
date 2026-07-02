"""marimo notebook for Memory, Arrays, and Strings."""

import marimo

__generated_with = "0.23.8"
app = marimo.App(width="medium")

@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    instructions = mo.md("""
# Memory, Arrays, and Strings

This notebook covers references, arrays/lists, strings, and insertion sort.

## Learning Goals
- Explain references, arrays/lists, strings, and insertion sort.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/01_memory_arrays_strings/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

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

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-01_memory_arrays_strings-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _trace_insertion_sort(values):
        steps = []
        result = list(values)
        steps.append({"values": list(result), "placing": None, "note": f"start: {result}"})
        for i in range(1, len(result)):
            current = result[i]
            j = i - 1
            while j >= 0 and result[j] > current:
                result[j + 1] = result[j]
                j -= 1
            result[j + 1] = current
            steps.append({"values": list(result), "placing": j + 1, "note": f"placed {current} at index {j + 1}"})
        return steps

    sample_values = [5, 2, 4, 1]
    steps = _trace_insertion_sort(sample_values)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    highlights = [(current["placing"], "placed")] if current["placing"] is not None else []
    visualize_tab = mo.vstack([step_slider, render_sequence(current["values"], highlights), mo.md(current["note"])])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
