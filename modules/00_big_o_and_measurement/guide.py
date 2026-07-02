"""marimo notebook for Big O and Measurement."""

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
# Big O and Measurement

This notebook covers runtime growth, memory tradeoffs, timing experiments, and asymptotic notation.

## Learning Goals
- Explain runtime growth, memory tradeoffs, timing experiments, and asymptotic notation.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/00_big_o_and_measurement/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

## What Problem Does This Solve?

"Is this fast?" is a meaningless question without a second half: fast for what input size? A function that takes 3 milliseconds on 10 items and 3 seconds on 10,000 items is not simply "fast" or "slow" -- it has a *growth rate*, and that rate is what determines whether it survives contact with real-world data. Big O notation solves the problem of comparing algorithms independent of any particular machine, language, or input size, by describing how the *number of operations* scales as the input grows. This module also draws a line between counting operations on paper and actually timing code, because the two don't always agree in the ways beginners expect.

## Core Idea

`constant_lookup` does the same fixed amount of work no matter how large `values` is -- one bounds check, one index -- so it's O(1). `linear_contains` may have to inspect every element before concluding the target isn't there, so its cost grows directly with `len(values)`: O(n). `count_operations_for_nested_loop` is the more subtle case: the inner loop runs `i + 1` times for each `i` from `0` to `n - 1`, so the total number of `count += 1` calls is `1 + 2 + ... + n`, the classic triangular sum `n(n+1)/2`. The `n^2` term dominates as `n` grows, which is why this is O(n^2) even though no line of code literally says "square this." That's the core skill this module builds: counting how many times the innermost operation executes as a function of input size, then keeping only the dominant term.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `constant_lookup` | O(1) | O(1) |
| `linear_contains` | O(n) worst/average, O(1) best (target is first) | O(1) |
| `count_operations_for_nested_loop` | O(n^2) -- triangular sum n(n+1)/2 | O(1) |

Big O describes the worst case (or stated case) as input size grows without bound; it deliberately ignores constant factors and lower-order terms, which is why an O(n) algorithm with a huge constant can still be slower than an O(n^2) one on small, realistic inputs -- asymptotic notation is about *trend*, not a stopwatch reading. There's a second quiet assumption baked in: the **uniform cost model**, which treats every basic operation (one comparison, one memory access) as costing the same. Real hardware disagrees -- a read from CPU cache is roughly a hundred times faster than a read from main memory -- so an algorithm that scans memory sequentially can beat a "better" algorithm that jumps around, at sizes that matter. That gap between the paper model and the machine is exactly why this module pairs operation counting with actual measurement.

## Where You'll See This in the Real World

Every "will this scale?" conversation in software engineering is implicitly a Big O conversation: whether a database query degrades linearly or quadratically as row count grows, whether an API endpoint's response time is dominated by a nested loop over user records, whether a naive string-concatenation-in-a-loop turns an O(n) job into O(n^2). Interview-style algorithm questions exist largely because reasoning about growth rate is a proxy for whether someone can spot these problems before they hit production. Profilers and benchmarking tools (like Python's `timeit`) complement Big O by measuring wall-clock time on real hardware -- the two together answer "does this scale in theory?" and "is this actually fast enough here?"

## Tradeoffs & Alternatives

Counting operations on paper and timing code experimentally answer different questions and can disagree: a for-loop with a print statement inside might time slower than a vectorized equivalent doing the same O(n) work, because of interpreter overhead, cache locality, or I/O -- Big O says nothing about constant factors, and those constants are exactly what a stopwatch measures. Every other module in this curriculum leans on this vocabulary: binary search's O(log n) (see `02_binary_search`) is only a meaningful improvement over linear search's O(n) because you understand how those two curves diverge as n grows; a hash table's average O(1) lookup (see `11_hash_tables`) is worth learning to distrust in the worst case for exactly the reasons this module introduces.

## A Bit of History

The underlying notation was introduced by the German number theorist Paul Bachmann in 1894 to describe the growth of functions, and was popularized shortly after by Edmund Landau -- which is why Big O is sometimes called a "Landau symbol." It remained primarily a tool of pure mathematics for decades. Donald Knuth is widely credited with popularizing Big O notation specifically for algorithm analysis in computer science, notably through *The Art of Computer Programming* and a widely cited 1976 article standardizing its use, adapting a century-old mathematical tool into the standard vocabulary for describing algorithmic efficiency.

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-00_big_o_and_measurement-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _trace_linear_contains(values, target):
        steps = []
        comparisons = 0
        for index, value in enumerate(values):
            comparisons += 1
            if value == target:
                steps.append({"index": index, "comparisons": comparisons, "note": f"comparisons={comparisons}: values[{index}]={value} == {target}, found"})
                return steps
            steps.append({"index": index, "comparisons": comparisons, "note": f"comparisons={comparisons}: values[{index}]={value} != {target}, keep scanning"})
        steps.append({"index": None, "comparisons": comparisons, "note": f"comparisons={comparisons}: {target} not found"})
        return steps

    sample_values = [4, 8, 15, 16, 23, 42]
    target = 23
    steps = _trace_linear_contains(sample_values, target)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return sample_values, steps, step_slider


@app.cell
def _(mo, sample_values, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    highlights = [(current["index"], "checking")] if current["index"] is not None else []
    visualize_tab = mo.vstack([step_slider, render_sequence(sample_values, highlights), mo.md(current["note"])])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
