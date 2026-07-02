"""marimo notebook for Binary Search Trees."""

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
# Binary Search Trees

This notebook covers ordered trees, search, insert, traversal, and balance risks.

## Learning Goals
- Explain ordered trees, search, insert, traversal, and balance risks.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/06_binary_search_trees/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

## What Problem Does This Solve?

A sorted array supports O(log n) search (`02_binary_search`), but inserting into it is O(n) because everything after the insertion point has to shift. A linked list (`04_linked_lists`) supports O(1) insertion at a known point, but has no way to binary search at all -- there's no random access to jump to a midpoint. A binary search tree solves both at once by arranging nodes so the *tree shape itself* encodes sorted order: at every node, everything in the left subtree is smaller and everything in the right subtree is larger. That single ordering rule lets you search, insert, and traverse in sorted order all in roughly O(log n) -- when the tree stays balanced.

## Core Idea

The invariant is recursive and simple: for any `BSTNode`, every key in `left` is less than `root.key`, and every key in `right` is greater. `insert` walks that invariant to find where a new key belongs -- if `key < root.key` it recurses left, if `key > root.key` it recurses right, and rebuilds the path back up by reassigning `root.left`/`root.right` to the recursive call's return value. Note that if `key == root.key`, neither branch fires and the function just returns `root` unchanged -- this implementation silently drops duplicate keys rather than storing them or raising an error. `contains` exploits the exact same invariant but iteratively, using a `while` loop and a single `current` pointer instead of recursion, because search doesn't need to remember a path back up the way insertion's rebuild does. `inorder` visits left subtree, then the node itself, then right subtree, and because of the BST invariant that traversal order *is* sorted order -- a direct, elegant consequence of how the tree was built, not a separate sorting step. One core operation is deliberately absent from this module: **deletion**. It's the genuinely tricky one, with three cases of increasing difficulty -- a leaf just detaches; a node with one child is replaced by that child; but a node with *two* children can't simply be removed without orphaning a subtree, so the standard move is to overwrite its key with its in-order successor (the smallest key in its right subtree, which by the invariant is the next key in sorted order) and then delete that successor instead -- a node guaranteed to have at most one child, reducing the hard case to an easy one.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `insert` | O(h) where h is tree height -- O(log n) average, O(n) worst case | O(h) call stack (recursive) |
| `contains` | O(h) -- O(log n) average, O(n) worst case | O(1) (iterative, no recursion) |
| `inorder` | O(n) -- visits every node once | O(h) call stack, plus O(n) for the returned list |

The O(n) worst case is the module's central "balance risk": this implementation does no rebalancing, so inserting already-sorted keys (1, 2, 3, 4, 5...) degenerates the tree into a straight chain where every node has only a right child -- at that point `insert` and `contains` are no better than the linked list's O(n) traversal (`04_linked_lists`), despite looking like a tree in the code. Average-case O(log n) height assumes reasonably random insertion order, not a guarantee.

## Where You'll See This in the Real World

Balanced BST variants back many standard-library ordered containers -- Java's `TreeMap`/`TreeSet` and C++'s `std::map`/`std::set` are typically red-black trees, a self-balancing BST. Filesystem directory structures and database range-query indexes conceptually rely on the same "left is smaller, right is bigger" invariant, though production databases usually widen it into a B-tree for disk efficiency (see `13_b_trees`). Expression parsing and priority-ordered scheduling can also lean on ordered-tree structures for maintaining sorted state under frequent insertion.

## Tradeoffs & Alternatives

This module's BST has no self-balancing, so its worst-case height is unbounded; production systems use self-balancing variants (AVL trees, red-black trees) that perform extra rotation work on insert/delete specifically to guarantee O(log n) height no matter the insertion order -- a direct fix for the exact failure mode described above. B-trees (`13_b_trees`) solve a related but distinct problem: instead of bounding height with rotations, they widen each node to hold many keys, which matters when each level of descent is an expensive disk read rather than an in-memory comparison. Compared to a hash table (`11_hash_tables`), a BST keeps keys in sorted order and supports range queries and in-order traversal, which a hash table cannot do efficiently -- the same ordered-vs-hashed tradeoff discussed there.

## A Bit of History

Binary search trees as a general technique emerged from multiple independent lines of work around 1960 rather than a single credited inventor, making it one of the harder data structures in this curriculum to attribute precisely -- treat "who first described the BST" as an open, softly-answered question rather than a settled fact. What is precisely dated is the fix for the unbalanced-tree problem this module's implementation exhibits: Georgy Adelson-Velsky and Evgenii Landis published the AVL tree in 1962, the first self-balancing binary search tree, guaranteeing O(log n) height by performing local rotations after insertions and deletions that would otherwise unbalance the tree.

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-06_binary_search_trees-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _bst_insert(node, key):
        if node is None:
            return {"value": key, "left": None, "right": None}
        if key < node["value"]:
            node["left"] = _bst_insert(node["left"], key)
        else:
            node["right"] = _bst_insert(node["right"], key)
        return node

    def _to_render_tree(node):
        if node is None:
            return None
        children = [c for c in (_to_render_tree(node["left"]), _to_render_tree(node["right"])) if c is not None]
        return {"value": node["value"], "children": children}

    def _trace_bst_search(keys, target):
        root = None
        for key in keys:
            root = _bst_insert(root, key)
        steps = []
        visited = []
        node = root
        while node is not None:
            visited.append(node["value"])
            if target == node["value"]:
                steps.append({"visited": list(visited), "note": f"found {target}"})
                break
            if target < node["value"]:
                steps.append({"visited": list(visited), "note": f"{target} < {node['value']}, go left"})
                node = node["left"]
            else:
                steps.append({"visited": list(visited), "note": f"{target} > {node['value']}, go right"})
                node = node["right"]
        else:
            steps.append({"visited": list(visited), "note": f"{target} not found"})
        return root, steps

    sample_keys = [5, 3, 7, 2, 4, 6, 8]
    target = 6
    root, steps = _trace_bst_search(sample_keys, target)
    render_root = _to_render_tree(root)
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
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
