# Graphs

## Learning Goals
- Explain graph representations, BFS/DFS, Dijkstra, Prim, and topological sort.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/16_graphs/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/16_graphs/tests`.
6. Run `uv run pytest modules/16_graphs/tests` to verify the reference solution.

## Background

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

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
