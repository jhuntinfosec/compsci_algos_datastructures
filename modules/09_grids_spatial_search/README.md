# Grids and Spatial Search

## Learning Goals
- Explain nearest-neighbor search, grid bins, pruning, and tuning.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/09_grids_spatial_search/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/09_grids_spatial_search/tests`.
6. Run `uv run pytest modules/09_grids_spatial_search/tests` to verify the reference solution.

## Background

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

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
