# Disjoint Set Union (DSU)

## Learning Goals
- Explain union-find, path compression, rank, and Kruskal's MST algorithm.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/19_disjoint_set_union/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/19_disjoint_set_union/tests`.
6. Run `uv run pytest modules/19_disjoint_set_union/tests` to verify the reference solution.

## Background

## What Problem Does This Solve?

Some problems boil down to a repeated question: "are these two things already connected, directly or indirectly?" You could answer that by running BFS or DFS (`16_graphs`) from scratch every time, but that's wasteful when you're asking the question over and over as a graph is being built up edge by edge. A disjoint set union (DSU, also called union-find) solves this by maintaining a collection of non-overlapping groups and answering "same group?" and "merge these two groups" both in close to constant time, without ever needing to re-traverse the whole structure.

## Core Idea

`DSU` represents each group as a tree, where `self.parent[x]` points toward that tree's root, and a root is its own parent. `find(x)` walks up parent pointers until it hits a root, and `union(x, y)` merges two elements' groups by attaching one tree's root under the other's. Two optimizations, both present in this implementation, are what make it fast. First, **path compression**: `find`'s line `self.parent[x] = self.find(self.parent[x])` doesn't just return the root -- it rewrites `x`'s parent to point *directly* at the root on the way back up the recursion, so every future `find` on `x` (or on any node visited along that path) is a single hop. Second, **union by rank**: `union` doesn't arbitrarily pick which root becomes the new parent -- it uses `self.rank` (an upper bound on tree height) to always attach the shorter tree under the taller one's root, which keeps trees from growing tall in the first place. (An equally valid variant, **union by size**, attaches the tree with fewer *nodes* under the larger one -- same near-constant bound, and the size counts are sometimes useful in their own right, e.g. "how big is this connected component?") `kruskal_mst` puts both to work: sort every edge by weight, then walk edges cheapest-first, using `union` as a cycle check -- `union` returns `False` exactly when both endpoints are already in the same group, meaning adding that edge would create a cycle, so it's skipped.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `find` | O(alpha(n)) amortized -- near-constant in practice, over a long sequence of operations | O(1) extra (recursion depth shrinks as paths compress) |
| `union` | O(alpha(n)) amortized (dominated by two `find` calls) | O(1) extra |
| `kruskal_mst` | O(E log E) for the edge sort, plus O(E * alpha(V)) for the union-find operations | O(V + E) |

The near-constant `alpha(n)` bound (the inverse Ackermann function, which grows so slowly it's under 5 for any input size that could ever exist in practice) only holds because *both* optimizations are present together -- path compression alone or union by rank alone each give a weaker O(log n) amortized bound. It's also specifically an **amortized** guarantee over a sequence of operations, not a per-call promise: a single early `find` on a freshly built, uncompressed tree can still cost O(tree height) before compression flattens things out for everyone who queries that path afterward. For `kruskal_mst`, the O(E log E) edge sort dominates the total runtime -- the union-find work is comparatively free.

## Where You'll See This in the Real World

Kruskal's minimum spanning tree algorithm (built directly on `DSU` here) is used in network design problems -- laying the cheapest possible cable, pipe, or road network that connects every location, the same real-world use case described for Prim's algorithm in `16_graphs`. Compilers and image-processing libraries use union-find for connected-component labeling -- grouping pixels of the same region in a segmented image, or grouping variables that must share a register. Version control and distributed systems use union-find-like structures to track which nodes belong to the same cluster or partition after a sequence of merge operations.

## Tradeoffs & Alternatives

For "is everything connected?" or "find all connected components," BFS/DFS from `16_graphs` and DSU can answer the same underlying question, but DSU is the right tool specifically when edges (or unions) arrive incrementally over time and you need fast repeated connectivity checks between arbitrary pairs -- rerunning a full BFS/DFS after every new edge would be far more expensive. DSU's core limitation is that it only answers "are these connected?", not "what is the path between them?" -- if you need the actual path or its weight, a graph traversal or Dijkstra (`16_graphs`) is still required. Compared to Prim's MST algorithm (`16_graphs`, heap-based, grows a single tree from a start node), Kruskal's approach via DSU tends to win on sparse graphs where the edge sort is cheap relative to the vertex count, while Prim tends to win on dense graphs.

## A Bit of History

The union-find data structure and its path-compression optimization were developed and analyzed by multiple researchers through the 1960s and 1970s; the tight near-constant amortized bound most textbooks cite is due to Robert Tarjan's 1975 analysis, which proved the inverse-Ackermann-function bound for the combination of path compression and union by rank. Joseph Kruskal published his minimum spanning tree algorithm in 1956, making it one of the earliest results in what would become graph algorithm theory, predating the union-find optimizations that later made it fast in practice.

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
