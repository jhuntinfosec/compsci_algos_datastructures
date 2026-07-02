"""marimo notebook for Recursion and Invariants."""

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
# Recursion and Invariants

This notebook covers recursive decomposition, base cases, and loop invariants.

## Learning Goals
- Explain recursive decomposition, base cases, and loop invariants.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/03_recursion_and_invariants/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

## What Problem Does This Solve?

Some problems are naturally defined in terms of smaller versions of themselves: `n!` is `n` times `(n-1)!`, the sum of a list is its first element plus the sum of the rest, and "is this list sorted" can be checked one adjacent pair at a time. Recursion solves these by letting a function call itself on a smaller piece of the same problem, trusting that the smaller call will return the right answer -- you only have to prove the logic works for one step plus a base case, not the whole problem at once. The naive alternative is writing a bespoke iterative solution for each such problem from scratch; recursion gives a uniform template (base case + recursive case) that applies broadly, though not always most efficiently.

## Core Idea

Every recursive function here follows the same shape: a **base case** that can be answered directly without recursing, and a **recursive case** that reduces the problem and trusts the recursive call to solve it. `factorial` bottoms out at `n in (0, 1)`; `recursive_sum` bottoms out when `start >= len(values)`, meaning there's nothing left to add. The trustworthy part of recursion is really an inductive argument -- literally proof by induction, wearing code: the base case is the induction's anchor, and the recursive case is the inductive step ("if `factorial(n-1)` is correct, then `n * factorial(n-1)` is correct for `factorial(n)`"). A loop invariant is the same idea aimed at iteration: it's the inductive hypothesis you re-establish on every pass of the loop, so base case : recursive case :: invariant-before-loop : invariant-preserved-each-iteration. `is_sorted`, by contrast, is written iteratively -- it walks the list with a single loop checking `values[i-1] > values[i]` at each step, so despite living in this module, it never calls itself. Its **loop invariant** is worth stating precisely: after each iteration of the loop, every adjacent pair examined so far has been non-decreasing; if that invariant ever fails, the function returns `False` immediately rather than continuing to check.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `factorial` | O(n) | O(n) call stack -- Python has no tail-call optimization |
| `recursive_sum` | O(n) | O(n) call stack, one frame per element |
| `is_sorted` | O(n) | O(1) -- plain iterative loop, no recursion |

The O(n) space for `factorial` and `recursive_sum` is not optional overhead -- every recursive call keeps its own stack frame alive until it returns, and Python does not collapse or optimize away tail calls the way some functional languages do (Scheme's language standard *requires* tail-call elimination, so an idiomatic Scheme loop is literally a recursive call that reuses its own frame -- Python deliberately chose not to do this, partly to keep stack traces intact). That means `recursive_sum` on a list of a few thousand items can hit Python's default recursion limit (1000 frames) and raise `RecursionError` well before it hits any asymptotic wall, exactly the same practical caveat the graphs module flags for recursive `dfs` (see `16_graphs`).

## Where You'll See This in the Real World

Tree and graph traversal (see `06_binary_search_trees`, `16_graphs`) are naturally recursive because trees are themselves recursively defined -- a tree is a node plus two smaller trees. Parsers and compilers use recursive descent to handle nested grammar (an expression can contain a parenthesized expression, which can contain another expression). Divide-and-conquer sorts like merge sort (`17_sorting_algorithms`) are recursion applied to the "split, solve smaller pieces, combine" pattern. Loop invariants, the non-recursive half of this module, are the backbone of formally proving any loop-based algorithm correct -- including the shrinking-search-space invariant behind binary search (`02_binary_search`).

## Tradeoffs & Alternatives

Every recursive function can be rewritten iteratively with an explicit stack, trading Python's automatic call-stack bookkeeping for a manual one you control -- `depth_first_order` in `05_stacks_and_queues` is exactly that rewrite of recursive DFS, using an explicit `Stack` instead of the call stack, which avoids Python's recursion-depth ceiling entirely. Recursion tends to produce shorter, more directly-provable code when the problem is naturally self-similar (trees, nested structures), while iteration is usually the safer default in Python specifically because of the recursion limit and the per-frame memory cost that a tight iterative loop doesn't pay.

## A Bit of History

The mathematical theory underlying recursion -- recursive function theory -- was developed in the 1930s by logicians including Kurt Godel, Alonzo Church, and Stephen Kleene as part of formalizing what it means for a function to be "computable," well before electronic computers existed to run such functions. The formal tool for proving loops correct, the loop invariant, is most associated with Robert W. Floyd's 1967 paper "Assigning Meanings to Programs" and was extended into a full axiomatic system for reasoning about programs by C.A.R. Hoare in 1969 -- together their work is the foundation of what's now called Hoare logic, still the standard framework for formally verifying loop-based code.

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-03_recursion_and_invariants-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _trace_factorial(n):
        steps = []
        stack = []

        def factorial(k):
            stack.append(f"factorial({k})")
            steps.append({"items": list(stack), "note": f"call factorial({k})"})
            if k in (0, 1):
                result = 1
            else:
                result = k * factorial(k - 1)
            steps.append({"items": list(stack), "note": f"factorial({k}) -> {result}"})
            stack.pop()
            return result

        factorial(n)
        return steps

    n = 4
    steps = _trace_factorial(n)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_stack_or_queue

    current = steps[step_slider.value]
    top_index = len(current["items"]) - 1 if current["items"] else None
    visualize_tab = mo.vstack([
        step_slider,
        render_stack_or_queue(current["items"], highlight_index=top_index, highlight_label="active call"),
        mo.md(current["note"]),
    ])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
