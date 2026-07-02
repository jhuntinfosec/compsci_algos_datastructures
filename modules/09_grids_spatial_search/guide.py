"""marimo notebook for Grids and Spatial Search."""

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
# Grids and Spatial Search

This notebook covers nearest-neighbor search, grid bins, pruning, and tuning.

## Learning Goals
- Explain nearest-neighbor search, grid bins, pruning, and tuning.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/09_grids_spatial_search/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

## What Problem Does This Solve?

"Find the nearest coffee shop to my location" is a spatial query: given a query point, find the closest point among many, using 2D (or higher-dimensional) distance rather than equality. `nearest_linear` answers this the obvious way -- compute the distance to every point and keep the minimum -- which is correct but means every single query touches every single point, no matter how far away. A grid-based spatial index solves this by bucketing points into fixed-size cells, so a query can restrict its attention to nearby cells instead of the entire dataset, most of the time.

## Core Idea

`grid_cell` maps a continuous `(x, y)` point to a discrete `(col, row)` bucket by dividing each coordinate by `cell_size` and flooring it. `build_grid` groups every point into a dict keyed by its cell. `nearest_grid` then tries to exploit this structure: it first checks the query point's own cell for close matches, then -- and this is the part worth reading carefully -- it loops over **every occupied cell in the grid** (`for cell, pts in grid.items()`), computing the minimum possible distance from the query point to that cell's bounding box (via clamping the query coordinates into the cell's `[min, max]` range) before deciding whether to bother checking the actual points inside. This bounding-box check is a genuine pruning optimization -- it lets `nearest_grid` skip scanning the *points* inside distant cells -- but it does not skip the *cells* themselves; the outer loop still visits every occupied cell unconditionally.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `grid_cell` | O(1) | O(1) |
| `build_grid` | O(n) | O(n) |
| `nearest_linear` | O(n) always | O(1) extra |
| `nearest_grid` | O(c) to visit all occupied cells, plus O(p) for points in cells that pass the bounding-box prune, where c = number of occupied cells and p <= n | O(1) extra beyond the grid |

This is the detail worth being honest about: `nearest_grid` is **not** O(1) or even sublinear in the worst case. Because it iterates every occupied cell to compute a bounding-box distance, its best case is still O(c) -- proportional to how many cells are occupied, not how many are actually near the query -- and its true worst case degrades to O(n) if `cell_size` is chosen so poorly that most points end up close enough to survive the prune (e.g., cells much larger than the average nearest-neighbor distance, or a very unevenly clustered dataset). The performance of this structure is entirely dependent on tuning `cell_size` to roughly match the density of the data -- too small and points smear across a huge number of nearly-empty cells (the O(c) cell walk dominates); too large and every point crowds into a few cells the prune can't eliminate (back to a linear point scan). Get it wrong in either direction and this is just a slower way to do a linear scan. The production version of this idea fixes the all-cells walk too: instead of iterating every occupied cell, start at the query point's own cell and search outward in expanding **rings** of neighboring cells, stopping as soon as the best distance found so far is smaller than the distance to the next ring -- making query cost proportional to how far away the answer actually is, not to how many cells the dataset occupies. This implementation keeps the simpler all-cells loop so the bounding-box pruning idea stays front and center.

## Where You'll See This in the Real World

Uniform spatial grids (also called "bucket grids" or "bin-lattice" structures) are a staple of real-time collision detection in physics engines and games, where objects are rebinned into grid cells every frame and only same-cell/neighbor-cell pairs are checked for collisions. Geographic information systems use grid indexing to accelerate "find nearby points of interest" queries. Particle simulations use spatial hashing grids to find nearby particles for force calculations without checking every pair.

## Tradeoffs & Alternatives

`10_spatial_trees` solves the exact same nearest-neighbor problem with a k-d tree instead of a grid, and the contrast is instructive: a grid requires you to choose `cell_size` up front, and picking it badly (too large, too small, or mismatched to non-uniform point density) can make performance collapse toward linear scan, as shown above. A k-d tree adapts to the data's actual distribution automatically -- it partitions on the median at each level, so dense and sparse regions are both handled reasonably without any tuning parameter -- at the cost of a more complex, tree-structured implementation and O(n log n)-ish build time versus a grid's O(n) build. Neither structure has a smaller worst case than the other in adversarial conditions, but the grid's worst case is more directly your own fault (bad tuning), while the tree's worst case is more inherent to the data's structure.

## A Bit of History

Uniform grid spatial indexing doesn't have a single well-documented inventor or founding paper the way binary search or the B-tree do -- it emerged gradually from computational geometry and computer graphics research through the 1970s-80s as a practical, easy-to-implement alternative to tree-based spatial indexes, and remains one of the first techniques taught for spatial partitioning specifically because the underlying idea (divide space into equal boxes) is so directly intuitive.

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-09_grids_spatial_search-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _trace_build_grid(points, cell_size, query):
        from math import floor

        def grid_cell(point):
            return (floor(point[0] / cell_size), floor(point[1] / cell_size))

        grid = {}
        steps = []
        for i, point in enumerate(points):
            cell = grid_cell(point)
            grid.setdefault(cell, []).append((f"p{i}", point))
            cells_sorted = sorted(grid.keys())
            buckets = [grid[c] for c in cells_sorted]
            highlight_index = cells_sorted.index(cell)
            steps.append({"buckets": buckets, "index": highlight_index, "note": f"insert p{i}={point} into cell {cell}"})

        q_cell = grid_cell(query)
        cells_sorted = sorted(grid.keys())
        buckets = [grid[c] for c in cells_sorted]
        q_index = cells_sorted.index(q_cell) if q_cell in grid else None
        occupancy = "(occupied)" if q_index is not None else "(empty, scan neighbor cells)"
        steps.append({"buckets": buckets, "index": q_index, "note": f"query {query} -> cell {q_cell} {occupancy}"})
        return steps

    sample_points = [(0, 0), (1, 1), (5, 5), (6, 4), (2, 8)]
    cell_size = 3
    query = (1, 2)
    steps = _trace_build_grid(sample_points, cell_size, query)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_buckets

    current = steps[step_slider.value]
    visualize_tab = mo.vstack([
        step_slider,
        render_buckets(current["buckets"], highlight_index=current["index"]),
        mo.md(current["note"]),
    ])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
