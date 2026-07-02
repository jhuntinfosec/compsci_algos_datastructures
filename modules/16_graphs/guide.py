"""marimo notebook for Graphs."""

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
# Graphs

This notebook covers graph representations, BFS/DFS, Dijkstra, Prim, and topological sort.

## Learning Goals
- Explain graph representations, BFS/DFS, Dijkstra, Prim, and topological sort.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/16_graphs/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

## What Problem Does This Solve?

Trees (`06_binary_search_trees`, `13_b_trees`) model strictly hierarchical relationships -- one parent, no cycles. Plenty of real relationships aren't hierarchical at all: cities connected by roads, web pages linked to each other, people connected by friendship, tasks that depend on other tasks. A graph -- nodes plus edges, with no restriction on how they connect -- is the general-purpose structure for "things connected to other things." This module covers the core question you can ask of a graph (how do I visit everything? what's the shortest/cheapest path? what's the minimum-cost way to connect everything? what order must I do these tasks in?) and one canonical algorithm for each.

## Core Idea

BFS and DFS both visit every reachable node exactly once, but in different orders, using different data structures to remember what's next: BFS uses a FIFO queue and explores level-by-level (all neighbors before any neighbor's neighbors), while this module's `dfs` uses recursion (which is really an implicit stack) and dives as deep as possible before backtracking. Dijkstra generalizes BFS to *weighted* edges: instead of "closest by hop count," it tracks the cheapest known distance to each node in a min-heap and always expands the currently-cheapest frontier node next, only ever updating a neighbor's distance if a cheaper path was just found (this implementation uses **lazy deletion** -- stale, superseded heap entries are just skipped when popped, via the `if distance != distances[node]: continue` check, rather than removed up front; pushing a duplicate entry is O(log n) while finding-and-updating an existing one in a plain binary heap is O(n), which is why this workaround beats decrease-key in Python -- see `08_heaps_priority_queues`). Prim's MST algorithm reuses that exact same lazy-heap machinery, but greedily grows a *single connected tree* by always adding the cheapest edge that reaches a new, unvisited node -- it answers "connect everyone as cheaply as possible," not "reach everyone as cheaply as possible from one start." Topological sort answers a different question entirely: given a directed graph of dependencies, is there a valid order to process everything? This implementation uses Kahn's algorithm -- repeatedly peel off nodes with no remaining incoming edges (in-degree 0) -- and if nodes remain stuck with unresolved dependencies at the end, that's proof the graph has a cycle, which is why it raises `ValueError`. (An equally standard alternative runs DFS and emits each node as its recursion finishes; reversing that finish order is also a valid topological sort.) One more choice worth noticing: everything here represents the graph as an **adjacency list** -- a dict mapping each node to its neighbors -- which costs O(V + E) space and makes "iterate my neighbors" cheap. The alternative, an adjacency *matrix* (a V x V grid of booleans or weights), answers "is there an edge between u and v?" in O(1) but costs O(V^2) space regardless of how few edges exist, which is why adjacency lists win for the sparse graphs most real workloads produce.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `bfs` | O(V + E) | O(V) for the seen set and queue |
| `dfs` | O(V + E) | O(V) for the seen set, plus O(V) recursion depth in the worst case (a long chain) |
| `dijkstra` | O((V + E) log V) with the lazy-deletion binary heap | O(V + E) for distances and heap entries |
| `prim_mst` | O(E log V) with the lazy-deletion binary heap | O(V + E) |
| `topological_sort` | O(V + E) | O(V) for the in-degree map and queue |

`V` is the number of nodes and `E` the number of edges. The `log V` factor in Dijkstra and Prim comes from the heap push/pop; strictly, lazy deletion can leave up to E stale entries in the heap, making the bound O(E log E) -- but since E <= V^2, `log E <= 2 log V`, so the two forms differ only by a constant factor. Both algorithms also assume non-negative edge weights. Dijkstra is simply incorrect on graphs with negative weights, and the *reason* is worth internalizing: its greedy strategy finalizes a node's distance the moment that node is the cheapest thing on the frontier, on the logic that any other route to it must pass through a frontier node that's already more expensive. A negative edge breaks that logic -- a path that looks more expensive now could get cheaper later -- so the "finalized" distance can be wrong. Handling negative weights requires Bellman-Ford instead, which isn't in this curriculum. The recursive `dfs` here has a real, practical caveat beyond big-O: Python's default recursion limit (1000 frames) means `dfs` on a graph with a long path can hit `RecursionError` well before it hits any asymptotic wall.

## Where You'll See This in the Real World

BFS finds shortest paths in unweighted graphs -- social network "degrees of separation," and puzzle solvers that treat game states as graph nodes. Dijkstra's algorithm is the basis for road-network routing in mapping software, and for link-state routing protocols like OSPF, which compute shortest paths across a network of routers. Prim's and Kruskal's MST algorithms (see `19_disjoint_set_union` for Kruskal, built on union-find) are used in network design -- laying cable or pipe to connect a set of locations at minimum total cost. Topological sort is what build systems (`make`, task runners like `dbt`), package managers resolving install order, and spreadsheet formula-recalculation engines use to decide a valid execution order from a dependency graph.

## Tradeoffs & Alternatives

Dijkstra and Prim look almost identical in this code -- both are "greedily grow from a lazy min-heap frontier" -- but they answer different questions: Dijkstra tracks *distance from one source to every node*, Prim tracks *cheapest way to connect every node into one tree*, and swapping one algorithm's logic for the other's question gives a wrong answer even though the code shape is so similar. For MST specifically, Prim (heap-based, grows one tree) and Kruskal (sort all edges, use union-find from `19_disjoint_set_union` to avoid cycles) are both correct and both O(E log V)-ish; Prim tends to win on dense graphs, Kruskal on sparse ones, mostly because Kruskal's up-front edge sort dominates its cost. For unweighted shortest paths, BFS alone is simpler and cheaper than reaching for Dijkstra with all edge weights set to 1 -- don't pay for a heap you don't need.

## A Bit of History

Dijkstra's algorithm was conceived by Edsger W. Dijkstra in 1956 and published in 1959 in "A Note on Two Problems in Connexion with Graphs" -- by his own later account, he designed it in about twenty minutes on a cafe terrace, without paper, as a demonstration of what a computer could usefully compute. Prim's algorithm is usually dated to Robert C. Prim's 1957 paper, though the same method was described earlier by Vojtech Jarnik in 1930, so some sources call it the Jarnik-Prim algorithm. Kahn's algorithm for topological sorting is attributed to Arthur B. Kahn's 1962 paper. BFS and DFS as formal traversal strategies were established as graph theory matured through the mid-20th century; DFS in particular has informal roots stretching back to 19th-century systematic maze-solving techniques (commonly associated with Tremaux), so treat "who invented DFS" as a much softer claim than the other, more precisely dated algorithms here.

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-16_graphs-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _trace_bfs(graph, start):
        from collections import deque

        parent = {start: None}
        order = [start]
        frontier = deque([start])
        steps = [{"visited": list(order), "note": f"start at {start!r}"}]
        while frontier:
            node = frontier.popleft()
            for neighbor in graph.get(node, []):
                if neighbor not in parent:
                    parent[neighbor] = node
                    order.append(neighbor)
                    frontier.append(neighbor)
                    steps.append({"visited": list(order), "note": f"discover {neighbor!r} from {node!r}"})
        return parent, steps

    def _parent_to_tree(parent, root):
        children_map = {}
        for node, node_parent in parent.items():
            if node_parent is not None:
                children_map.setdefault(node_parent, []).append(node)

        def build_node(node):
            return {"value": node, "children": [build_node(child) for child in children_map.get(node, [])]}

        return build_node(root)

    sample_graph = {"a": ["b", "c"], "b": ["a", "d"], "c": ["a", "d"], "d": ["b", "c", "e"], "e": ["d"]}
    start = "a"
    parent, steps = _trace_bfs(sample_graph, start)
    render_root = _parent_to_tree(parent, start)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return render_root, steps, step_slider


@app.cell
def _(mo, render_root, steps, step_slider):
    from shared.viz import render_tree

    current = steps[step_slider.value]
    visualize_tab = mo.vstack([
        step_slider,
        render_tree(render_root, set(current["visited"])),
        mo.md("BFS discovery tree so far -- " + current["note"]),
    ])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
