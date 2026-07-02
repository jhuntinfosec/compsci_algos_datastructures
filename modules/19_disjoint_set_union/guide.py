"""marimo notebook for Disjoint Set Union (DSU)."""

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
# Disjoint Set Union (DSU)

This notebook covers union-find, path compression, rank, and Kruskal's MST algorithm.

## Learning Goals
- Explain union-find, path compression, rank, and Kruskal's MST algorithm.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/19_disjoint_set_union/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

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

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-19_disjoint_set_union-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    class _DSU:
        def __init__(self, elements):
            self.parent = {el: el for el in elements}
            self.rank = {el: 0 for el in elements}

        def find(self, x):
            if self.parent[x] != x:
                self.parent[x] = self.find(self.parent[x])
            return self.parent[x]

        def union(self, x, y):
            root_x = self.find(x)
            root_y = self.find(y)
            if root_x == root_y:
                return False
            if self.rank[root_x] < self.rank[root_y]:
                self.parent[root_x] = root_y
            elif self.rank[root_x] > self.rank[root_y]:
                self.parent[root_y] = root_x
            else:
                self.parent[root_y] = root_x
                self.rank[root_x] += 1
            return True

    def _to_forest_tree(dsu, elements):
        children_map = {}
        roots = []
        for el in elements:
            parent = dsu.parent[el]
            if parent == el:
                roots.append(el)
            else:
                children_map.setdefault(parent, []).append(el)

        def build(node):
            return {"value": str(node), "children": [build(c) for c in children_map.get(node, [])]}

        return {"value": "forest", "children": [build(r) for r in roots]}

    def _trace_dsu_unions(elements, pairs):
        dsu = _DSU(elements)
        steps = [{"tree": _to_forest_tree(dsu, elements), "note": "initial: each element is its own set"}]
        for x, y in pairs:
            merged = dsu.union(x, y)
            note = f"union({x!r}, {y!r}) -> merged" if merged else f"union({x!r}, {y!r}) -> already same set"
            steps.append({"tree": _to_forest_tree(dsu, elements), "note": note})
        return steps

    sample_elements = ["a", "b", "c", "d", "e"]
    sample_pairs = [("a", "b"), ("c", "d"), ("a", "c"), ("a", "e")]
    steps = _trace_dsu_unions(sample_elements, sample_pairs)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_tree

    current = steps[step_slider.value]
    visualize_tab = mo.vstack([step_slider, render_tree(current["tree"], set()), mo.md(current["note"])])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
