"""marimo notebook for B-Trees."""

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
# B-Trees

This notebook covers multi-key search trees, node splitting, and disk-friendly branching.

## Learning Goals
- Explain multi-key search trees, node splitting, and disk-friendly branching.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/13_b_trees/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

## What Problem Does This Solve?

Binary search trees (`06_binary_search_trees`) give O(log n) search, but each node stores exactly one key and has at most two children -- so the tree gets *tall*. On disk or over a network, every level of tree you descend can mean a separate, slow I/O operation (a disk seek is roughly a million times slower than a comparison in RAM). A B-tree solves this by letting each node hold *many* keys and have *many* children, so the same number of keys can be stored in a much shorter, "wider" tree. Fewer levels means fewer disk reads to find anything -- which is the entire reason B-trees exist.

## Core Idea

Every node can hold up to `2t - 1` keys and `2t` children, where `t` is the `minimum_degree` (here, `t = 2` by default, making this specifically a **2-3-4 tree**: every node has 2, 3, or 4 children, with 1 to 3 keys). Keys within a node are kept sorted, and a node's `i`-th child holds all keys strictly between key `i-1` and key `i`, preserving the same "left is smaller, right is bigger" ordering invariant as a BST, just spread across more than two branches. The trick that keeps the tree balanced without any rebalancing pass is **proactive splitting**: `insert` never descends into a full node. Before recursing into any child, `_insert_non_full` checks if that child already has the maximum `2t - 1` keys, and if so, `_split_child` splits it in two and promotes its median key up to the parent *first*. Because the check happens on the way down rather than after inserting and discovering a node is now too full, the tree only ever grows by adding a new root layer (when the root itself was full) -- it can never become unbalanced.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `contains` | O(log_t n) node descents, O(t) work per node to scan its keys | O(1) extra (this implementation's `_contains` recurses, so O(log_t n) call stack) |
| `insert` | O(log_t n) descents, each doing O(t) work to shift keys/children, plus possible O(t) splits per level | O(log_t n) recursion depth |
| `_split_child` | O(t) -- copies roughly half of a node's keys and children | O(t) per split |

The base of the logarithm matters here: with `minimum_degree=2`, `log_t n` is `log_2 n`, no better than a balanced BST in big-O terms -- the real-world win comes from a *larger* `t` in production databases (often tens to hundreds), which shrinks the height dramatically by fitting more keys per disk page, even though the asymptotic notation looks similar. The `t=2` default in this module is chosen for pedagogical clarity (it's easy to trace a 2-3-4 tree by hand), not for realistic disk performance. In production, `t` isn't picked abstractly at all: node size is chosen to fill exactly one disk page (typically 4-16 KB), because the disk hands over a whole page per read whether you use it or not -- so a node that fills the page gets the maximum number of keys per I/O for free. Note also that this module implements `contains` and `insert` but not deletion, and that omission is deliberate: B-tree deletion is the genuinely hard operation, requiring the inverse of proactive splitting (merging underfull siblings or redistributing keys between them on the way down) to maintain the minimum-occupancy invariant.

## Where You'll See This in the Real World

B-trees and their variant B+trees are the backbone of most relational database indexes -- MySQL's InnoDB, PostgreSQL, SQLite, and Oracle all use B-tree-family structures for primary and secondary indexes. What databases actually deploy is almost always the **B+tree** variant: interior nodes hold only keys (no values), so far more of them fit per page, and every value lives in the leaves, which are chained together left-to-right -- a range scan ("all orders between two dates") descends once and then just walks the leaf chain sequentially instead of re-traversing the tree. Filesystems use them too: NTFS, HFS+/APFS, and ext4's directory indexing (`htree`, a B-tree variant) all rely on the same wide, shallow-tree idea to minimize disk seeks when looking up a file by name.

## Tradeoffs & Alternatives

A binary search tree stores the same sorted-key invariant but with only two children per node, so it takes roughly `log_2 n` levels to store n keys -- for a billion rows, around 30 levels versus perhaps 5-6 for a B-tree with a large `t`. When each level is a disk read, that difference is the whole reason databases don't use plain BSTs (or even self-balancing ones like a red-black tree) for on-disk indexes. Compared to a hash table (`11_hash_tables`), a B-tree keeps keys in sorted order, so it supports range scans ("all orders between two dates") that a hash table cannot do efficiently -- the classic reason to pick one structure over the other is "do I need ordered range queries, or just point lookups?"

## A Bit of History

The B-tree was introduced by Rudolf Bayer and Edward M. McCreight in 1972, while both were at Boeing Research Labs, specifically to organize large indexes efficiently on disk. What the "B" stands for has never been definitively confirmed by the original authors -- "balanced," "Bayer," and "Boeing" have all been suggested -- so it's genuinely an open trivia question rather than a settled fact.

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-13_b_trees-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    class _BTreeNode:
        def __init__(self, leaf=True):
            self.leaf = leaf
            self.keys = []
            self.children = []

    def _to_render_tree(node):
        label = ",".join(str(k) for k in node.keys)
        return {"value": label, "children": [_to_render_tree(c) for c in node.children]}

    def _split_child(parent, child_index, minimum_degree):
        degree = minimum_degree
        child = parent.children[child_index]
        sibling = _BTreeNode(leaf=child.leaf)
        median = child.keys[degree - 1]
        sibling.keys = child.keys[degree:]
        child.keys = child.keys[: degree - 1]
        if not child.leaf:
            sibling.children = child.children[degree:]
            child.children = child.children[:degree]
        parent.keys.insert(child_index, median)
        parent.children.insert(child_index + 1, sibling)

    def _insert_non_full(node, key, minimum_degree):
        index = len(node.keys) - 1
        if node.leaf:
            node.keys.append(None)
            while index >= 0 and key < node.keys[index]:
                node.keys[index + 1] = node.keys[index]
                index -= 1
            if index >= 0 and node.keys[index] == key:
                node.keys.pop()
                return
            node.keys[index + 1] = key
            return
        while index >= 0 and key < node.keys[index]:
            index -= 1
        if index >= 0 and node.keys[index] == key:
            return
        index += 1
        if len(node.children[index].keys) == 2 * minimum_degree - 1:
            _split_child(node, index, minimum_degree)
            if key > node.keys[index]:
                index += 1
            elif key == node.keys[index]:
                return
        _insert_non_full(node.children[index], key, minimum_degree)

    def _trace_btree_inserts(keys, minimum_degree):
        root = _BTreeNode()
        steps = []
        max_keys = 2 * minimum_degree - 1
        for key in keys:
            if len(root.keys) == max_keys:
                new_root = _BTreeNode(leaf=False)
                new_root.children = [root]
                root = new_root
                _split_child(root, 0, minimum_degree)
                steps.append({"tree": _to_render_tree(root), "note": f"root was full, split before inserting {key}"})
            _insert_non_full(root, key, minimum_degree)
            steps.append({"tree": _to_render_tree(root), "note": f"inserted {key}"})
        return steps

    sample_keys = [10, 20, 5, 6, 12, 30, 7, 17]
    minimum_degree = 2
    steps = _trace_btree_inserts(sample_keys, minimum_degree)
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
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
