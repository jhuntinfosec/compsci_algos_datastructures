"""marimo notebook for Skip Lists."""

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
# Skip Lists

This notebook covers randomized levels, fast search, insertion, and deletion.

## Learning Goals
- Explain randomized levels, fast search, insertion, and deletion.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/15_skip_lists/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

## What Problem Does This Solve?

A sorted linked list gives you easy insertion but forces O(n) search -- you can't jump to the middle the way `02_binary_search` does on an array, because there's no random access. A balanced binary search tree (`06_binary_search_trees`) fixes that with O(log n) search, insert, and delete, but only if you actively rebalance it -- plain BST inserts can degrade to a linked list on sorted input. A skip list solves the same problem with a much simpler trick: build several linked lists stacked on top of the bottom one, where each higher list skips over more elements, so a search can "fly" across large chunks of the list at the top level and drop down to refine its position, instead of walking one node at a time.

## Core Idea

Every node in `SkipList` has a `forward` array of pointers, one per level it participates in -- `SkipNode.__init__` sizes that array to `level`. The number of levels a given node gets is decided once, at insertion time, by `random_level`: starting at level 1, it keeps flipping a coin (`rng.random() < probability`) and climbing a level on every "heads," capped at `max_level`. This is the whole mechanism -- there is no rebalancing step anywhere. `contains`, `insert`, and `delete` all use the same traversal pattern: start at `self.head`, walk right at the *current* top level (`self.level - 1`) as far as possible without overshooting `value`, then drop down a level and repeat, accumulating an `update` array of "the last node visited at each level" along the way. That `update` array is exactly where `insert` and `delete` splice a node's `forward` pointers in or out. Because roughly half of nodes at level `k` also appear at level `k+1` (a `probability=0.5` coin flip), each level up roughly halves how many nodes you'd have to visit -- the same halving intuition as binary search, but built from independent randomness instead of a sorted array's structure.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `contains` | O(log n) expected, O(n) worst case (unlucky level draws) | O(1) extra |
| `insert` | O(log n) expected, O(n) worst case | O(1) extra per node (its own `forward` array, sized by `random_level`) |
| `delete` | O(log n) expected, O(n) worst case | O(1) extra |
| Overall structure | -- | O(n) expected total across all levels (geometric falloff per level) |

These bounds are *expected*, not guaranteed, because they depend on `random_level` producing a roughly balanced level distribution. A run of bad luck -- every coin flip landing "tails" -- degrades the whole structure toward a single-level linked list with O(n) search. There is no worst-case guarantee the way a rigorously self-balancing tree provides; the guarantee here is only ever probabilistic. But it's worth being precise about how safe that gamble is, because it differs from the BST's failure mode in kind, not just degree: a plain BST degenerates whenever the *input* is sorted -- a common, natural workload an adversary doesn't even need to construct -- whereas a skip list's balance depends only on its own private coin flips, which no input ordering can influence. The bad case isn't just unlikely; the O(log n) bound holds *with high probability*, meaning the odds of meaningful degradation fall off polynomially in n -- for any realistically sized list, a badly unbalanced skip list is a lottery-jackpot event rather than something a user can trigger.

## Where You'll See This in the Real World

Redis uses skip lists internally to implement its sorted-set (`ZSET`) type, specifically because they're simpler to implement correctly and to make concurrent than a balanced tree while still supporting O(log n) range queries. LevelDB and RocksDB (and the MemTable inside many other LSM-tree-based storage engines) use skip lists to keep recently-written keys in sorted, searchable order in memory before they're flushed to disk. Lucene, the search library underlying Elasticsearch and Solr, has used skip-list-like structures to accelerate posting-list intersection.

## Tradeoffs & Alternatives

Skip lists and balanced binary search trees (`06_binary_search_trees`) solve the exact same problem -- ordered data with expected O(log n) search, insert, and delete -- but get there by different means: a BST family member like a red-black or AVL tree earns its balance guarantee through deterministic structural rules and rotations enforced on every insert, while a skip list earns *expected* balance for free from randomization, with no rotation logic at all. That makes skip lists noticeably simpler to implement and reason about correctly, at the cost of trading a hard worst-case guarantee for a probabilistic one. The simplicity pays off doubly under concurrency, which is why Redis and Java's `ConcurrentSkipListMap` chose skip lists: an insert touches only the few `forward` pointers recorded in its `update` array, leaving the rest of the structure readable throughout, whereas a tree rotation restructures whole subtrees at once -- forcing concurrent readers and writers to lock or coordinate around a much larger moving piece. Compared to a hash table (`11_hash_tables`), a skip list keeps elements in sorted order and supports range queries and "find the next larger element," which a hash table cannot do without a full scan -- the same ordered-vs-hashed tradeoff that shows up between BSTs and hash tables.

## A Bit of History

Skip lists were invented by William Pugh, who described them in a widely cited 1989 paper ("Skip Lists: A Probabilistic Alternative to Balanced Trees"), explicitly pitching them as an easier-to-implement substitute for balanced trees like AVL or red-black trees. Pugh's original motivation was pragmatic: balanced tree rebalancing logic is notoriously fiddly to implement correctly, and randomization sidesteps that complexity almost entirely.

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-15_skip_lists-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _trace_skip_search(levels, target):
        steps = []
        for level_index in range(len(levels) - 1, -1, -1):
            level = levels[level_index]
            for idx, value in enumerate(level):
                if value == target:
                    steps.append({"level_index": level_index, "level": list(level), "idx": idx, "note": f"level {level_index}: {value} == {target}, found"})
                    return steps
                if value > target:
                    steps.append({"level_index": level_index, "level": list(level), "idx": idx, "note": f"level {level_index}: {value} > {target}, drop down"})
                    break
            else:
                last_idx = len(level) - 1 if level else None
                steps.append({"level_index": level_index, "level": list(level), "idx": last_idx, "note": f"level {level_index}: reached end of level, drop down"})
        return steps

    sample_levels = [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 4, 7, 10], [1, 10]]
    target = 6
    steps = _trace_skip_search(sample_levels, target)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    highlights = [(current["idx"], "current")] if current["idx"] is not None else []
    visualize_tab = mo.vstack([step_slider, render_sequence(current["level"], highlights), mo.md(current["note"])])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
