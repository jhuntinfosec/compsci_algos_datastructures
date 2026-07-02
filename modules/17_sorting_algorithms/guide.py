"""marimo notebook for Sorting Algorithms."""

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
# Sorting Algorithms

This notebook covers divide-and-conquer, Merge Sort, Quick Sort, pivot choices, stability, and recursion tree.

## Learning Goals
- Explain divide-and-conquer, Merge Sort, Quick Sort, pivot choices, stability, and recursion tree.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/17_sorting_algorithms/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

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

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-17_sorting_algorithms-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _trace_quick_sort(values):
        steps = []
        arr = list(values)
        steps.append({"arr": list(arr), "pivot": None, "i": None, "j": None, "note": f"start: {arr}"})

        def partition(low, high):
            pivot = arr[high]
            i = low - 1
            steps.append({"arr": list(arr), "pivot": high, "i": i, "j": None, "note": f"partition[{low}:{high}], pivot={pivot}"})
            for j in range(low, high):
                if arr[j] <= pivot:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]
                    steps.append({"arr": list(arr), "pivot": high, "i": i, "j": j, "note": f"{arr[i]} <= pivot {pivot}, swap into i={i}"})
                else:
                    steps.append({"arr": list(arr), "pivot": high, "i": i, "j": j, "note": f"arr[j={j}]={arr[j]} > pivot {pivot}, no swap"})
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            steps.append({"arr": list(arr), "pivot": i + 1, "i": i + 1, "j": None, "note": f"place pivot {pivot} at index {i + 1}"})
            return i + 1

        def quick_sort_rec(low, high):
            if low < high:
                p = partition(low, high)
                quick_sort_rec(low, p - 1)
                quick_sort_rec(p + 1, high)

        quick_sort_rec(0, len(arr) - 1)
        steps.append({"arr": list(arr), "pivot": None, "i": None, "j": None, "note": f"sorted: {arr}"})
        return steps

    sample_values = [5, 2, 9, 1, 5, 6]
    steps = _trace_quick_sort(sample_values)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    highlights = []
    if current["pivot"] is not None:
        highlights.append((current["pivot"], "pivot"))
    if current["i"] is not None:
        highlights.append((current["i"], "i"))
    if current["j"] is not None:
        highlights.append((current["j"], "j"))
    visualize_tab = mo.vstack([step_slider, render_sequence(current["arr"], highlights), mo.md(current["note"])])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
