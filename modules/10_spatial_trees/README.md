# Spatial Trees

## Learning Goals
- Explain quadtrees, k-d trees, spatial bounds, and nearest-neighbor search.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/10_spatial_trees/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/10_spatial_trees/tests`.
6. Run `uv run pytest modules/10_spatial_trees/tests` to verify the reference solution.

## Background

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

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
