"""marimo notebook for Linked Lists."""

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
# Linked Lists

This notebook covers nodes, references, singly linked lists, and local pointer updates.

## Learning Goals
- Explain nodes, references, singly linked lists, and local pointer updates.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/04_linked_lists/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

## What Problem Does This Solve?

An array needs one contiguous block of memory, so inserting or removing an element from the middle means shifting every element after it -- expensive, and it also means growing the array can require allocating an entirely new, larger block and copying everything over. A linked list solves the insertion/removal problem by giving up contiguity: each element (`Node`) stores its value plus a reference to the *next* node, so the collection can grow one node at a time, scattered anywhere in memory, and inserting a node just means rewiring a couple of references instead of shifting anything. The cost of that flexibility is that you lose the array's ability to jump straight to index `k` -- you can only get there by walking references one at a time from the front.

## Core Idea

`LinkedList` tracks a single `head` reference; everything else is reached by following `.next` pointers, one node at a time -- this is a **singly** linked list, and critically, it keeps no `tail` reference. `prepend` exploits that structure directly: `self.head = Node(value, self.head)` creates a new node whose `.next` is the old head, then repoints `head` to it -- a pure O(1) operation touching only two references, no matter how long the list is. `append`, `delete`, and `to_list` all have to *find* their target first by walking `current = current.next` from `self.head`, because there's no shortcut to "the end" or to any middle node without traversing from the front. `delete` demonstrates the classic linked-list rewiring pattern: track both `previous` and `current` as you walk, and when you find the target, splice it out by pointing `previous.next` past it (`previous.next = current.next`) -- or, if the match is the very first node, repoint `self.head` itself, since there's no `previous` to update. That head-special-case is common enough that there's a standard trick to erase it: a **sentinel** (or dummy) node -- a permanent, valueless node sitting before the real head -- means every real node has a `previous`, so the "is it the first node?" branch disappears and one splice rule covers everything. This implementation keeps the special case visible on purpose, because handling it by hand is the lesson.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `prepend` | O(1) | O(1) |
| `append` | O(n) -- no tail pointer, must walk to the end | O(1) |
| `delete` | O(n) worst case -- must walk to find the target | O(1) |
| `to_list` | O(n) | O(n) for the returned list |

The O(n) `append` is a direct, load-bearing consequence of this specific implementation choosing not to maintain a `tail` reference -- a design that keeps `Node`/`LinkedList` simpler to reason about but means repeatedly appending to build up a list of length n costs O(n^2) total, not O(n). A doubly linked list or one that tracks `tail` explicitly would make `append` O(1), at the cost of extra bookkeeping on every insert and delete to keep that second reference correct.

## Where You'll See This in the Real World

`collections.deque` in Python's standard library is implemented as a doubly linked list of blocks internally, which is exactly why it offers O(1) append/pop from *both* ends, unlike a plain Python list (see how `05_stacks_and_queues` relies on `deque` for its `Queue`). Operating system kernels use linked lists pervasively for things like process scheduling queues and free-memory block lists, precisely because insertion and removal must be O(1) without shifting other entries. Undo/redo history and music-player "next track" chains are natural fits for the prepend/traverse pattern this module builds.

## Tradeoffs & Alternatives

An array-backed list gives O(1) random access by index and better cache locality (contiguous memory means fewer cache misses while scanning), but insertion/deletion in the middle costs O(n) due to shifting -- exactly the tradeoff `01_memory_arrays_strings`'s `insertion_sort` pays for repeatedly with `result[j + 1] = result[j]`. The linked list also pays a real memory tax the big-O table hides: every element carries a whole extra `Node` object (in CPython, dozens of bytes of object header plus the `next` reference) just to hold one value, where an array of n values stores them with essentially no per-element overhead beyond the references themselves. A third variant, the **circular** linked list -- the last node's `next` points back to the first instead of `None` -- suits inherently cyclic workloads like round-robin scheduling, where "after the last, wrap to the first" is the natural traversal. A linked list flips that: O(1) insertion/deletion at a known position (once you're there), but O(n) just to *reach* that position, and no way to binary search it at all (see `02_binary_search`, which explicitly requires random access). Stacks and queues (`05_stacks_and_queues`) are often taught as abstract LIFO/FIFO APIs that could be backed by either a linked list or an array -- this module's `LinkedList` shows the pointer-rewiring machinery that a linked-list-backed version of those structures would need internally.

## A Bit of History

The linked list is among the oldest data structures in computer science, developed by Allen Newell, Cliff Shaw, and Herbert A. Simon in the mid-1950s for their Information Processing Language (IPL), built to support the list-manipulation needs of early AI programs like the Logic Theorist. That work directly influenced John McCarthy's design of Lisp shortly after, a language built almost entirely around linked-list (cons-cell) structures -- making the linked list one of the few data structures whose early history is unusually well documented and attributed.

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-04_linked_lists-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _trace_traversal(values):
        steps = []
        for index in range(len(values)):
            steps.append({"current": index, "note": f"current -> node holding {values[index]!r}"})
        steps.append({"current": None, "note": "current -> None (end of list)"})
        return steps

    sample_values = ["a", "b", "c", "d"]
    steps = _trace_traversal(sample_values)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return sample_values, steps, step_slider


@app.cell
def _(mo, sample_values, steps, step_slider):
    from shared.viz import render_linked_chain

    current = steps[step_slider.value]
    pointers = [(current["current"], "current")] if current["current"] is not None else []
    visualize_tab = mo.vstack([step_slider, render_linked_chain(sample_values, pointers), mo.md(current["note"])])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
