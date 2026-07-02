"""marimo notebook for Stacks and Queues."""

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
# Stacks and Queues

This notebook covers LIFO/FIFO APIs, array implementations, DFS, and BFS.

## Learning Goals
- Explain LIFO/FIFO APIs, array implementations, DFS, and BFS.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/05_stacks_and_queues/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

## What Problem Does This Solve?

Plenty of algorithms need to track "what to do next" in a specific order, and the order itself is the whole algorithm -- explore the most recently discovered option first, or explore things in the order you discovered them. A generic list technically supports both (`.append`/`.pop()` from the end, or `.append`/pop from the front), but exposing the *general* list API invites bugs like popping from the wrong end by accident. `Stack` and `Queue` solve this by offering a narrow, purpose-built interface -- push/pop for last-in-first-out, enqueue/dequeue for first-in-first-out -- and, more importantly, this module uses that narrow interface as the engine for two different graph traversal orders: `depth_first_order` and `breadth_first_order` are identical except for which of these two structures drives the frontier.

## Core Idea

`Stack` wraps a plain Python `list`, pushing and popping from the end (`self._items.append`, `self._items.pop()`) -- that end is cheap because Python lists are backed by a resizable array with spare capacity, so no shifting is needed. `Queue` wraps `collections.deque` rather than a list, and that choice is deliberate: `enqueue` appends to the right, `dequeue` pops from the left (`popleft()`), and `deque` is specifically implemented (as a doubly linked block structure, see `04_linked_lists`) to make *both* ends O(1) -- a plain list's `pop(0)` would have to shift every remaining element down by one. `breadth_first_order` and `depth_first_order` reuse the exact same traversal skeleton -- track a `seen` set, pull one node from the frontier, record it, push its unvisited neighbors -- and differ only in whether that frontier is a FIFO `deque` (explore in discovery order, level by level) or a LIFO `Stack` (explore the most recently discovered branch first, diving deep before backtracking). One subtle line in `depth_first_order` deserves a comment it doesn't have: neighbors are pushed in `reversed(...)` order. A stack pops last-in-first-out, so pushing `[b, c]` as-is would visit `c` before `b`; reversing before pushing makes the traversal visit each node's neighbors in their listed order, matching what recursive DFS would do.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `Stack.push` / `Stack.pop` | Amortized O(1) (list append/pop from the end) | O(1) per call |
| `Queue.enqueue` / `Queue.dequeue` | O(1) (deque append/popleft at either end) | O(1) per call |
| `breadth_first_order` / `depth_first_order` | O(V + E) | O(V) for the seen set and frontier |

"Amortized" for the stack matters: an individual `list.append` occasionally triggers an internal resize and copy, but Python overallocates so that cost is spread thin across many calls, averaging out to O(1) -- the same amortized-doubling idea the hash table's resize relies on (see `11_hash_tables`). The queue's O(1) on *both* ends is the entire reason it's built on `deque` instead of a list -- swap in a list and `dequeue`'s `pop(0)` becomes O(n), silently turning `breadth_first_order` from O(V+E) into O(V^2) on a dense frontier.

## Where You'll See This in the Real World

Function call stacks (the mechanism behind every recursive call in `03_recursion_and_invariants`), undo/redo history, and expression evaluation (matching parentheses, evaluating postfix notation) are classic stack use cases. Task schedulers, print queues, and message brokers are FIFO queues by design -- first request in, first one served. `breadth_first_order`'s traversal pattern is exactly how BFS finds shortest paths in unweighted graphs and how web crawlers explore links level by level (see `16_graphs` for the full BFS/DFS treatment with weighted variants like Dijkstra).

## Tradeoffs & Alternatives

Both structures here trade the flexibility of a general-purpose list for a restricted, hard-to-misuse API -- you cannot accidentally pop from the wrong end because the interface doesn't expose the other end at all. Backing `Stack` with an array-based Python list (as done here) versus a linked list (`04_linked_lists`) is largely a wash in big-O terms for push/pop at one end, but the array version has better cache locality; a linked-list-backed stack would need a `head` reference only, no traversal, since every operation happens at one fixed end. For priority-based ordering rather than strict insertion order, a heap-backed priority queue (`08_heaps_priority_queues`) is the right structure -- these FIFO/LIFO structures don't reorder by priority.

## A Bit of History

The stack as a formal data structure is generally credited to Friedrich L. Bauer and Klaus Samelson, who filed a patent on the technique (describing it via the "cellar principle") in the late 1950s for use in compiler expression evaluation; related mechanisms for deferred computation had been informally sketched even earlier, including by Alan Turing, so the precise "first" is somewhat contested and best treated as a mid-to-late-1950s development rather than a single dated invention. The queue as an abstract concept is far older, rooted directly in everyday first-come-first-served waiting lines, and its formal treatment in computer science (particularly through queueing theory) draws on Agner Krarup Erlang's early-20th-century work analyzing telephone traffic.

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-05_stacks_and_queues-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _trace_stack_ops(ops):
        steps = []
        stack = []
        for op, value in ops:
            if op == "push":
                stack.append(value)
                note = f"push({value})"
            else:
                popped = stack.pop()
                note = f"pop() -> {popped}"
            steps.append({"items": list(stack), "note": note})
        return steps

    sample_ops = [("push", 1), ("push", 2), ("push", 3), ("pop", None), ("push", 4)]
    steps = _trace_stack_ops(sample_ops)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_stack_or_queue

    current = steps[step_slider.value]
    top_index = len(current["items"]) - 1 if current["items"] else None
    visualize_tab = mo.vstack([
        step_slider,
        render_stack_or_queue(current["items"], highlight_index=top_index, highlight_label="top"),
        mo.md(current["note"]),
    ])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
