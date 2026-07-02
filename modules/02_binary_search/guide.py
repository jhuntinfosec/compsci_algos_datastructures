"""marimo notebook for Binary Search."""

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
# Binary Search

This notebook covers linear scan, binary search, missing values, and boundary conditions.

## Learning Goals
- Explain linear scan, binary search, missing values, and boundary conditions.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/02_binary_search/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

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

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-02_binary_search-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _trace_binary_search(values, target):
        steps = []
        low, high = 0, len(values) - 1
        while low <= high:
            mid = (low + high) // 2
            if values[mid] == target:
                steps.append({"low": low, "high": high, "mid": mid, "note": f"found {target} at index {mid}"})
                break
            if values[mid] < target:
                steps.append({"low": low, "high": high, "mid": mid, "note": f"{values[mid]} < {target}, search right half"})
                low = mid + 1
            else:
                steps.append({"low": low, "high": high, "mid": mid, "note": f"{values[mid]} > {target}, search left half"})
                high = mid - 1
        else:
            steps.append({"low": low, "high": high, "mid": None, "note": f"{target} not found"})
        return steps

    sample_values = [1, 3, 5, 7, 9, 11, 13]
    target = 11
    steps = _trace_binary_search(sample_values, target)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return sample_values, steps, step_slider


@app.cell
def _(mo, sample_values, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    highlights = [
        (current[key], label)
        for key, label in (("low", "low"), ("mid", "mid"), ("high", "high"))
        if current[key] is not None
    ]
    visualize_tab = mo.vstack([step_slider, render_sequence(sample_values, highlights), mo.md(current["note"])])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
