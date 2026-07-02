"""marimo notebook for Spatial Trees."""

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
# Spatial Trees

This notebook covers quadtrees, k-d trees, spatial bounds, and nearest-neighbor search.

## Learning Goals
- Explain quadtrees, k-d trees, spatial bounds, and nearest-neighbor search.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/10_spatial_trees/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

## What Problem Does This Solve?

Nearest-neighbor search on 2D (or higher-dimensional) points needs an ordering the way binary search needs sorted data -- but points don't have one natural total order the way numbers do. `09_grids_spatial_search` solves this with a fixed-size grid, which works well but needs `cell_size` tuned to the data. A k-d tree ("k-dimensional tree") solves the same problem without any tuning parameter, by recursively splitting the point set in half using the *data itself* -- alternating which coordinate axis it splits on at each level -- so the tree's shape naturally adapts to however the points happen to be distributed.

## Core Idea

`kd_tree` builds the structure recursively: at each call, it picks a splitting `axis` (alternating x, y, x, y... as `depth % len(points[0])`), sorts the current point set along that axis, and picks the *median* point as this node's value -- everything before the median goes left, everything after goes right. Because the split axis rotates with depth, the tree carves space with alternating vertical and horizontal cuts, each one balanced around the median point. `nearest_in_tree` searches by first descending toward the query point the same way binary search descends toward a target -- following whichever child is on the same side of the splitting axis as the query -- to quickly find a good candidate `best`. Then, critically, it checks the other branch too: `abs(query[axis] - point[axis]) < dist(best, query)` asks "could a point on the *other* side of this split still be closer than my current best?" If the query point is close enough to the splitting line, the true nearest neighbor could be on the other side, so the search backtracks into that branch; if not, that whole subtree is safely pruned.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `kd_tree` (build) | O(n log^2 n) -- O(log n) levels of recursion, each re-sorting its subset in O(m log m), summing to O(n log^2 n) rather than the O(n log n) a textbook median-of-medians build would achieve | O(n) for the tree |
| `nearest_in_tree` | O(log n) average for well-balanced, low-dimensional data; O(n) worst case | O(log n) average recursion depth |

The build cost here is a direct consequence of this specific implementation: it calls `sorted()` on the full point list at *every* recursive call rather than partitioning around a precomputed median in linear time, so the sort cost compounds across O(log n) levels. `nearest_in_tree`'s worst case matters too -- if the pruning check almost always concludes "yes, check the other side," the search degenerates toward visiting most of the tree, which is exactly what happens as the number of dimensions grows (the well-known "curse of dimensionality" for k-d trees) or when points are adversarially clustered near splitting boundaries.

## Where You'll See This in the Real World

k-d trees are used in computer graphics and computational geometry for nearest-neighbor and range queries -- ray tracing acceleration structures, photon mapping, and mesh processing. Machine learning libraries like scikit-learn use k-d trees (and the related ball tree) to accelerate k-nearest-neighbors classification and radius queries when the number of dimensions is modest. Robotics and motion-planning systems use k-d trees to efficiently find the nearest previously-explored configuration in algorithms like RRT (Rapidly-exploring Random Trees).

## Tradeoffs & Alternatives

`09_grids_spatial_search` and this module solve the identical nearest-neighbor problem with fundamentally different strategies: the grid partitions *space* into fixed-size boxes regardless of where the data actually is, while the k-d tree partitions the *data* itself into balanced halves, adapting automatically to dense and sparse regions alike. The grid is simpler to build (O(n), no sorting) but its performance hinges on choosing `cell_size` well; the k-d tree needs no tuning but costs more to build and, in high dimensions, its pruning check tends to fail to eliminate branches, degrading toward a full scan -- the same curse of dimensionality that affects most tree-based spatial indexes (a rough rule of thumb: past a couple dozen dimensions, k-d trees stop beating brute force, which is why high-dimensional workloads like embedding search reach for ball trees or approximate methods like locality-sensitive hashing instead). Nearest-neighbor isn't the only query the splitting structure supports, either: the same axis-aligned cuts answer **range queries** ("all points inside this rectangle") by descending only into subtrees whose region overlaps the query box. A quadtree (not implemented in this module, but a common relative) takes a third approach, recursively subdividing 2D space into four fixed quadrants rather than splitting on the data's median, which is closer in spirit to the grid's fixed-partition approach but hierarchical.

## A Bit of History

The k-d tree was introduced by Jon Louis Bentley in a 1975 paper, "Multidimensional Binary Search Trees Used for Associative Searching" -- the same Bentley whose *Programming Pearls* later became a classic reference for binary search itself (see `02_binary_search`). The quadtree, a related but distinct spatial-partitioning idea, is credited to Raphael Finkel and Jon Louis Bentley in a 1974 paper -- the same Bentley again -- making the two structures near-contemporaries developed by overlapping researchers.

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-10_spatial_trees-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _kd_tree(points, depth=0):
        if not points:
            return None
        axis = depth % len(points[0])
        ordered = sorted(points, key=lambda point: point[axis])
        mid = len(ordered) // 2
        return {
            "point": ordered[mid],
            "axis": axis,
            "left": _kd_tree(ordered[:mid], depth + 1),
            "right": _kd_tree(ordered[mid + 1:], depth + 1),
        }

    def _to_render_tree(node):
        if node is None:
            return None
        children = [c for c in (_to_render_tree(node["left"]), _to_render_tree(node["right"])) if c is not None]
        return {"value": str(node["point"]), "children": children}

    def _nearest_in_tree_traced(tree, query, best, visited, steps):
        from math import dist

        if tree is None:
            return best
        point = tree["point"]
        visited.append(str(point))
        if best is None or dist(point, query) < dist(best, query):
            best = point
            steps.append({"visited": list(visited), "note": f"visit {point}, new best {best}"})
        else:
            steps.append({"visited": list(visited), "note": f"visit {point}, best stays {best}"})
        axis = tree["axis"]
        first, second = ("left", "right") if query[axis] < point[axis] else ("right", "left")
        best = _nearest_in_tree_traced(tree[first], query, best, visited, steps)
        if abs(query[axis] - point[axis]) < dist(best, query):
            best = _nearest_in_tree_traced(tree[second], query, best, visited, steps)
        return best

    def _trace_nearest(points, query):
        tree = _kd_tree(points)
        render_root = _to_render_tree(tree)
        visited, steps = [], []
        _nearest_in_tree_traced(tree, query, None, visited, steps)
        return render_root, steps

    sample_points = [(2, 3), (5, 4), (9, 6), (4, 7), (8, 1), (7, 2)]
    query = (9, 2)
    render_root, steps = _trace_nearest(sample_points, query)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return render_root, steps, step_slider


@app.cell
def _(mo, render_root, steps, step_slider):
    from shared.viz import render_tree

    current = steps[step_slider.value]
    visualize_tab = mo.vstack([
        step_slider,
        render_tree(render_root, set(current["visited"])),
        mo.md(current["note"]),
    ])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
