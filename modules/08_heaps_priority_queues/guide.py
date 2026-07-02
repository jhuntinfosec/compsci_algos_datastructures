"""marimo notebook for Heaps and Priority Queues."""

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
# Heaps and Priority Queues

This notebook covers heap invariants, push/pop, priority queues, and heapsort.

## Learning Goals
- Explain heap invariants, push/pop, priority queues, and heapsort.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/08_heaps_priority_queues/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

## What Problem Does This Solve?

A task scheduler, an event simulator, and Dijkstra's algorithm all share the same need: repeatedly pull out the "most urgent" item from a changing collection. A sorted list keeps the minimum at index 0 (O(1) to peek), but inserting a new item means finding its place and shifting everything after it -- O(n). An unsorted list makes insertion O(1) but finding the minimum means scanning everything -- also O(n). A binary heap solves this by only *partially* ordering the data: not fully sorted, but structured enough that the minimum (or maximum) is always accessible in O(1) and both insertion and removal cost only O(log n).

## Core Idea

`MinPriorityQueue` stores `(priority, item)` pairs in a plain Python list, `self._heap`, using the standard implicit binary tree encoding: the children of index `idx` live at `2*idx + 1` and `2*idx + 2`. The invariant is the **heap property**: every node's priority is less than or equal to both of its children's priorities -- so the smallest element is always at index 0, but siblings and deeper nodes are not required to be sorted relative to each other, which is the whole reason a heap is cheaper to maintain than a fully sorted structure. (This is a **min-heap**; flipping the comparison gives a **max-heap** where the *largest* element sits at the root. Python's `heapq` only provides min-heaps, so the idiomatic way to get max-heap behavior is to push negated priorities and negate again on the way out -- the smallest negative is the largest original.) `push` appends the new pair at the end (preserving the tree's shape) then calls `_sift_up` to swap it toward the root until the heap property is restored. `pop` swaps the last element into the root's position (again preserving shape), removes what was the actual root, then calls `_sift_down` to swap that misplaced element toward its correct depth. `update_priority` is notably different from the other two: it does a linear scan through `self._heap` to find the target item by value, then sifts in the appropriate direction depending on whether the new priority is smaller or larger than the old one.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `push` | O(log n) -- append is O(1), `_sift_up` bubbles at most tree-height levels | O(1) extra |
| `pop` | O(log n) -- `_sift_down` bubbles at most tree-height levels | O(1) extra |
| `update_priority` | O(n) -- linear scan to find the item, then O(log n) to resift | O(1) extra |
| `heapsort` | O(n log n) -- n pushes, each O(log n), then n pops, each O(log n) | O(n) for the heap |
| `is_min_heap` | O(n) -- checks every parent/child pair once | O(1) extra |

The O(n) cost of `update_priority` is worth calling out explicitly: this is a **decrease-key** operation, and finding the item to update is the bottleneck, not the resift. Python's own `heapq` module doesn't support decrease-key at all for exactly this reason -- it's why `16_graphs`'s Dijkstra implementation sidesteps the problem entirely with lazy deletion (pushing a fresh, smaller entry and skipping stale ones on pop) rather than searching for and updating an existing entry in place.

## Where You'll See This in the Real World

Python's `heapq` module and Java's `PriorityQueue` are binary heaps used directly for task scheduling, event-driven simulation, and merging sorted streams. Operating system schedulers use priority queues to decide which process runs next. Dijkstra's shortest-path algorithm and Prim's minimum spanning tree algorithm (both in `16_graphs`) are built directly on top of a min-heap to always expand the cheapest known frontier node next. Huffman coding, used in compression formats like DEFLATE (zip, gzip, PNG), repeatedly merges the two lowest-frequency nodes using a min-heap.

## Tradeoffs & Alternatives

Compared to a sorted array, a heap gives up full ordering (you cannot cheaply ask "what's the 5th smallest?") in exchange for O(log n) insert instead of O(n). Compared to a binary search tree (`06_binary_search_trees`), a heap is simpler and uses less memory (no left/right pointers -- just a flat array), but a BST supports fast arbitrary search and in-order traversal, which a heap does not (finding an arbitrary item in a heap, as `update_priority` shows, is O(n)). If you need both "find by key" and "find the minimum" efficiently, a hash table (`11_hash_tables`) tracking positions alongside the heap array -- an "indexed heap" -- fixes `update_priority`'s O(n) cost, at the price of extra bookkeeping this implementation deliberately leaves out for simplicity.

## A Bit of History

The binary heap and heapsort were introduced by J. W. J. Williams in a 1964 paper. Robert W. Floyd published an improved, in-place, linear-time heap-construction method shortly after, which is the "build-heap" trick most textbooks present today -- but it's worth noting that this module's `heapsort` builds its heap by pushing elements one at a time (n calls to `push`, each O(log n)), which is the straightforward O(n log n) construction, not Floyd's O(n) build-heap optimization.

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-08_heaps_priority_queues-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _trace_sift_up(initial, value):
        heap = list(initial)
        steps = []
        heap.append(value)
        idx = len(heap) - 1
        parent = (idx - 1) // 2
        steps.append({"heap": list(heap), "current": idx, "parent": parent, "note": f"insert {value} at index {idx}, parent is index {parent} ({heap[parent]})"})
        while idx > 0 and heap[idx] < heap[parent]:
            heap[idx], heap[parent] = heap[parent], heap[idx]
            steps.append({"heap": list(heap), "current": parent, "parent": None, "note": f"{value} < parent, swap up to index {parent}"})
            idx = parent
            parent = (idx - 1) // 2
            if idx > 0:
                steps.append({"heap": list(heap), "current": idx, "parent": parent, "note": f"compare {value} to parent index {parent} ({heap[parent]})"})
        steps.append({"heap": list(heap), "current": idx, "parent": None, "note": f"sift-up complete, {value} settled at index {idx}"})
        return steps

    initial_heap = [1, 3, 2, 7, 4]
    value = 0
    steps = _trace_sift_up(initial_heap, value)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    highlights = [(current["current"], "current")]
    if current["parent"] is not None:
        highlights.append((current["parent"], "parent"))
    visualize_tab = mo.vstack([step_slider, render_sequence(current["heap"], highlights), mo.md(current["note"])])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
